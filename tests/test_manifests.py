import json
import pathlib
import unittest
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
MCP_URL = "https://mcp.radar-normativo.com.mx/mcp"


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
        self.assertEqual(server["url"], MCP_URL)

        plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(plugin["name"], "radar-normativo-mx")
        self.assertEqual(plugin["mcpServers"], "./.mcp.json")
        self.assertTrue((ROOT / "skills/derecho-mexicano/SKILL.md").is_file())

        market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
        self.assertEqual(market["name"], "radar-normativo-mx")
        self.assertEqual(len(market["plugins"]), 1)
        self.assertEqual(market["plugins"][0]["name"], "radar-normativo-mx")

    def test_official_mcp_registry_server_json(self) -> None:
        data = json.loads((ROOT / "server.json").read_text(encoding="utf-8"))
        self.assertEqual(data["name"], "io.github.CoyStan/radar-normativo-mx")
        self.assertEqual(data["remotes"][0]["type"], "streamable-http")
        self.assertEqual(data["remotes"][0]["url"], MCP_URL)

    def test_no_em_dashes_or_versioned_lean(self) -> None:
        for path in ROOT.rglob("*"):
            if not path.is_file() or ".git" in path.parts:
                continue
            if path.suffix in {".json", ".md", ".yml", ".yaml"}:
                text = path.read_text(encoding="utf-8")
                self.assertNotIn("\u2014", text, f"Found em-dash in {path}")
                self.assertNotIn("Lean 4", text, f"Found disallowed versioned Lean string in {path}")

    def test_live_mcp_endpoint_tools_list(self) -> None:
        req = urllib.request.Request(
            MCP_URL,
            data=json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {}}).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "Accept": "application/json, text/event-stream",
                "User-Agent": "radar-normativo-mcp-ci/1.0",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            self.assertEqual(resp.status, 200)
            raw = resp.read().decode("utf-8")
        for line in raw.splitlines():
            if line.startswith("data:"):
                raw = line[5:].strip()
                break
        payload = json.loads(raw)
        tools = payload["result"]["tools"]
        self.assertGreaterEqual(len(tools), 15)
        for tool in tools:
            self.assertTrue(tool["annotations"]["readOnlyHint"])
            self.assertFalse(tool["annotations"]["destructiveHint"])


if __name__ == "__main__":
    unittest.main()
