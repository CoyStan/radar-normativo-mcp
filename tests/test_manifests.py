import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
MCP_URL = "https://mcp.radar-normativo.com.mx/mcp"
CLAUDE_MCP_URL = MCP_URL + "/claude"


class TestManifests(unittest.TestCase):
    def test_gemini_extension_manifest(self) -> None:
        data = json.loads((ROOT / "gemini-extension.json").read_text(encoding="utf-8"))
        self.assertEqual(data["name"], "radar-normativo-mx")
        self.assertEqual(data["contextFileName"], "GEMINI.md")
        self.assertTrue((ROOT / data["contextFileName"]).is_file())
        server = data["mcpServers"]["radar-normativo-mx"]
        self.assertEqual(server["httpUrl"], MCP_URL)

    def test_claude_plugin_and_mcp_manifests(self) -> None:
        mcp = json.loads((ROOT / ".mcp.json").read_text(encoding="utf-8"))
        server = mcp["mcpServers"]["radar-normativo-mx"]
        self.assertEqual(server["type"], "http")
        self.assertEqual(server["url"], CLAUDE_MCP_URL)

        plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(plugin["name"], "radar-normativo-mx")
        self.assertNotIn("mcpServers", plugin)
        self.assertEqual(plugin["displayName"], "Radar Normativo MX")
        self.assertTrue((ROOT / "skills/derecho-mexicano/SKILL.md").is_file())

        market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
        self.assertEqual(market["name"], "radar-normativo-mx")
        self.assertEqual(len(market["plugins"]), 1)
        self.assertEqual(market["plugins"][0]["name"], "radar-normativo-mx")
        self.assertIn("once guías", market["plugins"][0]["description"])
        self.assertIn("eleven skills", plugin["description"])
        self.assertEqual(len(list((ROOT / "skills").glob("*/SKILL.md"))), 11)

    def test_plugin_versions_match(self):
        plugin, market, gemini = [
            json.loads((ROOT / path).read_text(encoding="utf-8"))
            for path in (".claude-plugin/plugin.json", ".claude-plugin/marketplace.json",
                         "gemini-extension.json")
        ]
        self.assertEqual(plugin["version"], market["metadata"]["version"])
        self.assertEqual(plugin["version"], market["plugins"][0]["version"])
        self.assertEqual(plugin["version"], gemini["version"])

    def test_official_mcp_registry_server_json(self) -> None:
        data = json.loads((ROOT / "server.json").read_text(encoding="utf-8"))
        self.assertEqual(data["name"], "io.github.CoyStan/radar-normativo-mx")
        self.assertEqual(data["remotes"][0]["type"], "streamable-http")
        self.assertEqual(data["remotes"][0]["url"], MCP_URL)

    def test_no_em_dashes_or_versioned_lean(self) -> None:
        for path in ROOT.rglob("*"):
            if not path.is_file() or ".git" in path.parts:
                continue
            if path.suffix in {".json", ".md", ".yml", ".yaml", ".sh"}:
                text = path.read_text(encoding="utf-8")
                self.assertNotIn("\u2014", text, f"Found em-dash in {path}")
                self.assertNotIn("Lean 4", text, f"Found disallowed versioned Lean string in {path}")


    def test_directory_plugin_subfolder_is_pure_and_in_sync(self) -> None:
        plugin_dir = ROOT / "plugin"
        allowed_suffixes = {".md", ".txt", ".json", ".yaml", ".yml", ".png", ""}
        for path in plugin_dir.rglob("*"):
            if not path.is_file():
                continue
            self.assertIn(path.suffix.lower(), allowed_suffixes, f"Disallowed file in plugin/: {path}")
            if path.suffix.lower() != ".png":
                head = path.read_bytes()[:2]
                self.assertNotEqual(head, b"#!", f"Shebang disallowed in plugin/: {path}")
        self.assertNotIn(".mcp.json", (plugin_dir / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
        self.assertNotIn("install", (plugin_dir / "README.md").read_text(encoding="utf-8").lower())
        self.assertEqual(
            (plugin_dir / ".claude-plugin/plugin.json").read_text(encoding="utf-8"),
            (ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"),
        )
        self.assertEqual(
            (plugin_dir / ".mcp.json").read_text(encoding="utf-8"),
            (ROOT / ".mcp.json").read_text(encoding="utf-8"),
        )
        root_skills = sorted(p.relative_to(ROOT / "skills") for p in (ROOT / "skills").rglob("SKILL.md"))
        plugin_skills = sorted(p.relative_to(plugin_dir / "skills") for p in (plugin_dir / "skills").rglob("SKILL.md"))
        self.assertEqual(plugin_skills, root_skills)
        for rel in root_skills:
            self.assertEqual(
                (plugin_dir / "skills" / rel).read_bytes(),
                (ROOT / "skills" / rel).read_bytes(),
                f"Skill drift in plugin/skills/{rel}",
            )


if __name__ == "__main__":
    unittest.main()
