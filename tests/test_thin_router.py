"""Guard the client router and its links without an Unreal installation."""
import json
from pathlib import Path
import re
import subprocess
import unittest
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
ROUTER = "skills/unreal-mcp/SKILL.md"
LEGACY = {
    "skills/unreal-mcp/references/setup.md": "Older installations used `TheConstructor`.",
    "skills/unreal-mcp/references/operations.md": "Older installations listed `TheConstructor.<Category>`.",
}


def anchors(markdown):
    used = set()
    for title in re.findall(r"^#{1,6}\s+(.+)$", markdown, re.MULTILINE):
        base = re.sub(r"[^\w -]", "", title.strip().lower()).replace(" ", "-")
        slug = base
        suffix = 0
        while slug in used:
            suffix += 1
            slug = f"{base}-{suffix}"
        used.add(slug)
    return used


class ThinRouter(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        names = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
        cls.files = {p: (ROOT / p).read_text(encoding="utf-8")
                     for p in names.decode().split("\0") if p}

    def test_no_retired_reference_or_names(self):
        retired = "skills/unreal-mcp/references/theconstructor.md"
        self.assertFalse((ROOT / retired).exists())
        self.assertNotIn(retired, self.files)
        for path, content in self.files.items():
            if path == "tests/test_thin_router.py":
                continue
            with self.subTest(path=path):
                lines = content.splitlines()
                if path in LEGACY:
                    self.assertEqual(lines.count(LEGACY[path]), 1)
                    lines.remove(LEGACY[path])
                self.assertNotRegex("\n".join(lines), r"(?i)theconstructor|rctools|node ninja|tcstairhost|dungeon")

    def test_relative_links(self):
        for path, content in self.files.items():
            if path != "README.md" and not (path.startswith("skills/") and path.endswith(".md")):
                continue
            for link in re.findall(r"\[[^\]]*\]\(([^)]+)\)", content):
                url = urlsplit(link.strip("<>"))
                if url.scheme or url.netloc:
                    continue
                with self.subTest(path=path, link=link):
                    source = ROOT / path
                    target = source.parent / unquote(url.path) if url.path else source
                    name = target.resolve().relative_to(ROOT).as_posix()
                    self.assertIn(name, self.files)
                    if url.fragment:
                        self.assertIn(unquote(url.fragment), anchors(self.files[name]))

    def test_discovery_and_safety(self):
        body = self.files[ROUTER]
        self.assertLessEqual(len(body.splitlines()), 85)
        self.assertNotRegex(body, r"\b(?:modular_|room_|feature_|pcg_|ABC)\w*")
        description = re.search(r"^description: (.+)$", body.split("---", 2)[1], re.MULTILINE)
        self.assertIsNotNone(description)
        for trigger in ("PCG", "PCG_", "Widgets", "WBP_", "Behavior Trees", "State Trees"):
            self.assertRegex(description.group(1), rf"\b{re.escape(trigger)}\b")
        for term in ("list_toolsets", "describe_toolset", "call_tool", "AgentSkillToolset",
                     "ListSkills", "GetSkills", "resources/list", "resources/read",
                     "Choose one for each operation; do not repeat a mutation through the other route",
                     "Preserve recoverability", "Avoid saves that would accept uncommitted drafts",
                     "Follow the project's build convention", "Not every successful tool has a success flag",
                     "Wait for compilation", "Control concurrent calls",
                     "Read the result's contract", "Mind PIE"):
            self.assertIn(term, body)
        self.assertIn(
            "A retired endpoint's absence is not a reason to recreate it, infer a renamed alias, "
            "or fall back immediately to unrestricted Python. Discover the owning operation first.",
            self.files["skills/unreal-mcp/references/operations.md"],
        )

    def test_skill_boundary(self):
        body = self.files["skills/unreal-skill/SKILL.md"]
        self.assertIn("**Agnostic**: Don't reference orchestration systems, role names, model names, "
                      "or anything about how the agent is wired up. Skills should work regardless "
                      "of the surrounding infrastructure.", body)
        self.assertIn("It does not create an agent, dispatch a task or evaluate a result", body)
        self.assertNotRegex(body, "(?i)supervisor|construction audit")

    def test_install_identity(self):
        manifest = json.loads(self.files[".claude-plugin/plugin.json"])
        self.assertEqual(manifest["name"], "bitconstructor-unreal-engine-skills")
        self.assertEqual(manifest["version"], "0.2.0")
        self.assertEqual(manifest["author"]["name"], "BitMechanic")
        self.assertIn("claude plugin details " + manifest["name"] + "@skills-dir", self.files["README.md"])
