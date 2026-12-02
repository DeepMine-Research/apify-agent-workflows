import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import unittest
from urllib.parse import parse_qs, unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
SLUG = re.compile(r"deepmine/[a-z0-9-]+")
LINK = re.compile(r"\[[^\]\n]+\]\(([^\s)]+)\)")
STORE = re.compile(r"https://apify\.com/(deepmine/[a-z0-9-]+)(?:/[a-z-]+)?")
FILENAMES = {
    "desktop": "claude-desktop-all-verticals.json",
    "vscode": "vscode-mcp.json",
    "claude-code": "claude-code-mcp.json",
}
GROUPS = {
    "marketing-growth": ["meta-ads", "tiktok", "instagram", "reddit", "youtube"],
    "sales-leads": ["google-maps", "linkedin", "serp-rag"],
    "ecommerce-property": ["amazon-ecommerce", "real-estate-travel"],
}
CATALOG_PATH = ROOT / "catalog" / "verticals.json"


def strict_json(content):
    def unique_object(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"Duplicate JSON key: {key}")
            result[key] = value
        return result

    def reject_constant(value):
        raise ValueError(f"Invalid JSON number: {value}")

    return json.loads(content, object_pairs_hook=unique_object, parse_constant=reject_constant)


def json_file(path):
    return strict_json(path.read_text(encoding="utf-8"))


CATALOG = json_file(CATALOG_PATH)
VERTICALS = {v["id"]: v for v in CATALOG["verticals"]}


def file_ref(vertical, url):
    prefix = f"{vertical['repo_url']}/blob/{vertical['branch']}/"
    path, _, anchor = url.partition("#")
    if not path.startswith(prefix):
        raise ValueError(f"Expected a file in {vertical['id']}: {url}")
    name = unquote(path[len(prefix):])
    relative = PurePosixPath(name)
    if not name or relative.is_absolute() or ".." in relative.parts:
        raise ValueError(f"Invalid source path: {url}")
    return name, anchor


def heading_ids(content):
    return {
        re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
        for title in re.findall(r"^#{1,6} (.+)$", content, flags=re.M)
    }


def remote_tools(url):
    endpoint = urlsplit(url)
    if (endpoint.scheme, endpoint.netloc, endpoint.path, endpoint.fragment) != (
        "https", "mcp.apify.com", "/", ""
    ):
        raise ValueError("Unexpected MCP endpoint")
    query = parse_qs(endpoint.query, strict_parsing=True)
    if set(query) != {"tools"} or len(query["tools"]) != 1:
        raise ValueError("The only MCP query parameter must be tools")
    return query["tools"][0].split(",")


def expected_tools(ids):
    return {tool for vid in ids for tool in VERTICALS[vid]["mcp"]["tools"]}


def source_links(vertical):
    yield vertical["mcp"]["source_url"]
    if vertical["skill_url"]:
        yield vertical["skill_url"]
    yield vertical["n8n"]["guide_url"]
    yield from (template["url"] for template in vertical["n8n"]["templates"])
    yield from (vertical["converters"] or {}).values()
    yield from (migration["guide_url"] for migration in vertical["migrations"])
    if vertical["id"] == "reddit":
        yield f"{vertical['repo_url']}/blob/{vertical['branch']}/mcp/agent-prompts.md"


def files_for_checks():
    result = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=ROOT, check=True, capture_output=True,
    )
    return [ROOT / os.fsdecode(path) for path in result.stdout.split(b"\0") if path]


class RepositoryTests(unittest.TestCase):
    def test_catalog_and_all_json(self):
        for path in files_for_checks():
            if path.suffix == ".json":
                with self.subTest(path=path.relative_to(ROOT)):
                    json_file(path)
        self.assertEqual(CATALOG["schema_version"], 1)
        self.assertEqual(CATALOG["mcp"]["remote_url"], "https://mcp.apify.com/")
        self.assertEqual(CATALOG["mcp"]["groups"], GROUPS)
        ids = [vid for group in GROUPS.values() for vid in group]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(len(CATALOG["verticals"]), len(ids))
        self.assertEqual(set(VERTICALS), set(ids))

    def test_vertical_records(self):
        for vid, vertical in VERTICALS.items():
            with self.subTest(vertical=vid):
                self.assertEqual(vertical["repo_url"],
                                 f"https://github.com/DeepMine-Research/{vid}-workflows")
                self.assertEqual(vertical["branch"], "main")
                actors = {a["slug"]: a for a in vertical["actors"]}
                self.assertEqual(len(actors), len(vertical["actors"]))
                self.assertTrue(actors)
                for slug, actor in actors.items():
                    self.assertRegex(slug, rf"^{SLUG.pattern}$")
                    self.assertTrue(actor["name"])
                    if actor.get("requires_access"):
                        self.assertIsNone(actor["store_url"])
                    else:
                        match = STORE.fullmatch(actor["store_url"])
                        self.assertIsNotNone(match)
                        self.assertEqual(match[1], slug)
                tools = vertical["mcp"]["tools"]
                self.assertEqual(len(tools), len(set(tools)))
                mcp_actors = {tool for tool in tools if "/" in tool}
                self.assertTrue(mcp_actors)
                self.assertLessEqual(mcp_actors, {s for s, a in actors.items() if a["store_url"]})
                self.assertTrue(vertical["flagship_actors"])
                self.assertLessEqual(set(vertical["flagship_actors"]), mcp_actors)
                self.assertTrue(vertical["routes"])
                for route in vertical["routes"]:
                    self.assertTrue(route["task"])
                    self.assertIn(route["actor"], mcp_actors)

                self.assertEqual(bool(vertical["converters"]), bool(vertical["migrations"]))
                pairs = set()
                for migration in vertical["migrations"]:
                    self.assertRegex(migration["source"], r"^[a-zA-Z0-9_-]+/[a-zA-Z0-9_-]+$")
                    self.assertTrue(migration["vendor"])
                    self.assertTrue(migration["profile"])
                    self.assertIn(migration["target"], actors)
                    key = (migration["source"], migration["profile"], migration["target"])
                    self.assertNotIn(key, pairs)
                    pairs.add(key)
                templates = vertical["n8n"]["templates"]
                self.assertTrue(templates)
                self.assertEqual(len(templates), len({t["path"] for t in templates}))
                for template in templates:
                    self.assertTrue(template["name"])
                    self.assertEqual(file_ref(vertical, template["url"]), (template["path"], ""))
                for url in source_links(vertical):
                    file_ref(vertical, url)

    def test_mcp_presets(self):
        def assert_tools(tools, ids):
            self.assertEqual(len(tools), len(set(tools)))
            self.assertSetEqual(set(tools), expected_tools(ids))

        for group, ids in GROUPS.items():
            with self.subTest(cursor=group):
                preset = json_file(ROOT / "mcp" / f"cursor-mcp-{group}.json")
                self.assertEqual(set(preset), {"mcpServers"})
                self.assertEqual(set(preset["mcpServers"]), {f"deepmine-{group}"})
                server = preset["mcpServers"][f"deepmine-{group}"]
                self.assertEqual(set(server), {"url"})
                assert_tools(remote_tools(server["url"]), ids)
        for client, key in (("vscode", "servers"), ("claude-code", "mcpServers")):
            with self.subTest(client=client):
                preset = json_file(ROOT / "mcp" / FILENAMES[client])
                self.assertEqual(set(preset), {key})
                self.assertEqual(set(preset[key]), {f"deepmine-{group}" for group in GROUPS})
                for group, ids in GROUPS.items():
                    server = preset[key][f"deepmine-{group}"]
                    self.assertEqual(set(server), {"type", "url"})
                    self.assertEqual(server["type"], "http")
                    assert_tools(remote_tools(server["url"]), ids)
        desktop = json_file(ROOT / "mcp" / FILENAMES["desktop"])
        self.assertEqual(set(desktop), {"mcpServers"})
        self.assertEqual(set(desktop["mcpServers"]), {"deepmine-all-verticals"})
        server = desktop["mcpServers"]["deepmine-all-verticals"]
        self.assertEqual(set(server), {"command", "args", "env"})
        self.assertEqual(server["command"], "npx")
        self.assertEqual(server["env"], {"APIFY_TOKEN": "YOUR_APIFY_TOKEN"})
        self.assertEqual(len(server["args"]), 4)
        self.assertEqual(server["args"][:3], ["-y", CATALOG["mcp"]["desktop_package"], "--tools"])
        assert_tools(server["args"][3].split(","), VERTICALS)

    def test_markdown_links_and_layout(self):
        known_urls = set()
        for vertical in VERTICALS.values():
            known_urls.add(vertical["repo_url"])
            known_urls.update(source_links(vertical))
            known_urls.update(a["store_url"] for a in vertical["actors"] if a["store_url"])
        known_urls.update(url.split("#")[0] for url in list(known_urls))
        for path in files_for_checks():
            if path.suffix != ".md":
                continue
            document = path.read_text(encoding="utf-8")
            with self.subTest(path=path.relative_to(ROOT)):
                self.assertTrue(document.endswith("\n"))
                fence, columns = False, None
                for line_number, line in enumerate(document.splitlines(), 1):
                    self.assertEqual(line, line.rstrip(), f"{path}:{line_number}")
                    if line.startswith("```"):
                        fence = not fence
                    if not fence and line.startswith("|"):
                        self.assertTrue(line.endswith("|"))
                        width = len(line.split("|")) - 2
                        if columns is None:
                            columns = width
                        self.assertEqual(width, columns, f"{path}:{line_number}")
                    else:
                        columns = None
                self.assertFalse(fence, f"Unclosed code fence: {path}")
                self.assertEqual(len(re.findall(r"^# ", document, flags=re.M)), 1)
                for link in LINK.findall(document):
                    target = urlsplit(link)
                    if target.scheme:
                        self.assertIn(link, known_urls)
                    else:
                        local = path.parent / unquote(target.path) if target.path else path
                        self.assertTrue(local.exists(), f"Broken link in {path.name}: {link}")
                        if target.fragment and local.suffix == ".md":
                            self.assertIn(target.fragment, heading_ids(local.read_text(encoding="utf-8")))
                slugs = {a["slug"] for v in VERTICALS.values() for a in v["actors"]}
                self.assertLessEqual(set(SLUG.findall(document)), slugs)

    def test_docs_cover_all_verticals(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        skill = (ROOT / "skills" / "apify-agent-workflows" / "SKILL.md").read_text(encoding="utf-8")
        self.assertRegex(skill, r"(?m)\A---\nname: apify-agent-workflows\ndescription: .+\n---\n")
        for vertical in VERTICALS.values():
            with self.subTest(vertical=vertical["id"]):
                self.assertIn(f"| {vertical['name']} |", readme)
                self.assertIn(f"]({vertical['repo_url']})", readme)
                self.assertIn(f"]({vertical['repo_url']})", skill)
                for template in vertical["n8n"]["templates"]:
                    self.assertIn(f"]({template['url']})", readme)
                for guide in {m["guide_url"].split("#")[0] for m in vertical["migrations"]}:
                    self.assertIn(guide, readme)
                for route in vertical["routes"]:
                    self.assertIn(f"`{route['actor']}`", skill)
                if vertical["skill_url"]:
                    self.assertIn(vertical["skill_url"], skill)

    def test_public_files_have_no_secret_or_private_text(self):
        private_words = ["myce" "lium", "securi" "tron", "anti" "gravity",
                         "vigi" "lante", "biz" ".sqlite", "company" "-brain",
                         "relay" "-promote", "crown" " jewel"]
        patterns = {
            "em dash": "\u2014",
            "internal reference": r"\b(?:[TD]|INC|A)-\d{2,5}\b",
            "private terminology": r"\b(?:" + "|".join(map(re.escape, private_words)) + r")\b",
            "local machine path": r"(?<![\w.-])/(?:ho" r"me|Us" r"ers)/\w",
            "service token": r"\b(?:apify_api_[A-Za-z0-9]{10,}|gh[pousr]_[A-Za-z0-9]{10,}"
                             r"|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9_-]{12,}"
                             r"|AIza[A-Za-z0-9_-]{20,}|xox[baprs]-[A-Za-z0-9-]{10,})",
            "private key": r"-----BEGIN [A-Z ]{0,20}PRIVATE KEY-----",
            "embedded HTTP credentials": r"https?://[^/\s:@]+:[^/@\s]+@",
        }
        for path in files_for_checks():
            data = path.read_text(encoding="utf-8")
            for label, pattern in patterns.items():
                self.assertFalse(re.search(pattern, data, flags=re.I),
                                 f"{path.relative_to(ROOT)} contains {label}")

    def test_catalog_cli(self):
        for launcher in ((sys.executable, "catalog.py"), ("node", "catalog.mjs")):
            with self.subTest(script=launcher[1]):
                command = [launcher[0], str(ROOT / "scripts" / launcher[1])]
                listing = subprocess.check_output(command, cwd=ROOT.parent, text=True)
                self.assertEqual([line.split("\t")[0] for line in listing.splitlines()], list(VERTICALS))
                result = subprocess.check_output([*command, "google-maps"], cwd=ROOT.parent, text=True)
                self.assertEqual(strict_json(result), VERTICALS["google-maps"])
                invalid = subprocess.run([*command, "unknown"], capture_output=True)
                self.assertEqual(invalid.returncode, 2)
                self.assertFalse(invalid.stdout)


class SiblingTests(unittest.TestCase):
    def check_sibling(self, vertical):
        roots = os.environ.get("WORKFLOW_SIBLINGS_ROOTS")
        parents = [Path(p).expanduser() for p in roots.split(os.pathsep) if p] if roots else [ROOT.parent]
        repo_name = vertical["repo_url"].rsplit("/", 1)[1]
        checkout = next((parent / repo_name for parent in parents if (parent / repo_name / ".git").exists()), None)
        if checkout is None:
            if os.environ.get("WORKFLOW_REQUIRE_SIBLINGS") == "1":
                self.fail(f"Required checkout missing: {repo_name}")
            self.skipTest(f"Checkout absent: {repo_name}")

        def git(*args):
            return subprocess.check_output(["git", "-C", checkout, *args], text=True)

        tracked = set(git("ls-tree", "-r", "--name-only", "HEAD").splitlines())
        contents = {}

        def read(path):
            self.assertIn(path, tracked, f"{repo_name}: missing tracked file")
            if path not in contents:
                contents[path] = git("show", f"HEAD:{path}")
            return contents[path]

        def check_url(url):
            path, anchor = file_ref(vertical, url)
            body = read(path)
            if anchor:
                self.assertIn(anchor, heading_ids(body), f"Missing link target: {url}")
            return body

        self.assertEqual(git("remote", "get-url", "origin").strip()
                         .removesuffix(".git").replace("git@github.com:", "https://github.com/"),
                         vertical["repo_url"])
        for url in set(source_links(vertical)):
            check_url(url)
        if vertical["id"] == "youtube":
            source = strict_json(check_url(CATALOG["mcp"]["desktop_package_source"]))
            self.assertIn(CATALOG["mcp"]["desktop_package"], str(source["mcpServers"]))
        source = strict_json(check_url(vertical["mcp"]["source_url"]))
        original = (next(iter(source["mcpServers"].values())) if "mcpServers" in source
                    else source["remotes"][0])
        self.assertEqual(remote_tools(original["url"]), vertical["mcp"]["tools"])
        readme = read("README.md")
        for actor in vertical["actors"]:
            if actor["store_url"]:
                self.assertIn(actor["store_url"], LINK.findall(readme))
            else:
                self.assertIn(actor["slug"], readme)
        self.assertEqual(
            {t["path"] for t in vertical["n8n"]["templates"]},
            {path for path in tracked if re.fullmatch(r"(?:workflows/)?n8n/[^/]+\.json", path)},
        )
        for template in vertical["n8n"]["templates"]:
            body = strict_json(read(template["path"]))
            self.assertEqual(body["name"], template["name"])
            self.assertTrue(body.get("nodes"))
        skills = {p for p in tracked if p.startswith(("skills/", ".claude/skills/"))
                  and p.endswith("/SKILL.md")}
        expected_skill = vertical["skill_url"]
        if expected_skill:
            self.assertIn(file_ref(vertical, expected_skill)[0], skills)
        else:
            self.assertFalse(skills)
        docs = "\n".join(read(p) for p in sorted(tracked) if p.startswith("migrations/") and p.endswith(".md"))
        profiles = {}
        if "migrations/profiles.json" in tracked:
            profiles = strict_json(read("migrations/profiles.json"))
            profiles = profiles.get("profiles", profiles)
        for migration in vertical["migrations"]:
            with self.subTest(source=migration["source"], profile=migration["profile"]):
                self.assertIn(migration["source"], docs)
                guide = check_url(migration["guide_url"])
                selector = migration["profile"]
                self.assertIn(selector, guide + docs)
                if selector in profiles:
                    profile = profiles[selector]
                    target = profile.get("actor") or profile["target"]
                    self.assertEqual(target if "/" in target else f"deepmine/{target}", migration["target"])
                else:
                    self.assertIn(migration["target"], guide + docs)


def sibling_test(vertical):
    def test(self):
        self.check_sibling(vertical)
    return test


for vertical_id, details in VERTICALS.items():
    setattr(SiblingTests, f"test_{vertical_id.replace('-', '_')}_source", sibling_test(details))


if __name__ == "__main__":
    unittest.main()
