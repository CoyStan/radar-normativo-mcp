import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import unittest
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
MCP_URL = "https://mcp.radar-normativo.com.mx/mcp"
CLAUDE_MCP_URL = MCP_URL + "/claude"
SKILLS = ROOT / "skills"
NAMES = {
    "derecho-mexicano", "laboral-mx", "fiscal-mx", "amparo-constitucional-mx",
    "penal-mx", "civil-familiar-mx", "corporativo-mercantil-mx", "datos-consumidor-mx",
    "auditar-citas-mx", "cumplimiento-laboral-2027-mx", "impacto-reforma-mx",
}
SECTIONS = [
    "Cuándo usar", "Normas de partida (con `law_id` verificado)",
    "Método paso a paso con Radar MCP", "Trampas frecuentes",
    "Formato de respuesta", "Reglas invariables",
]
TOOLS = {
    "search_laws", "search_text", "resolve_urn", "resolve_many", "list_subarticles",
    "list_editions", "resolve_at_snapshot", "compare_units", "verify_text_hash", "find_relocated_nodes",
    "citations_to", "citations_from", "check_reform_impact", "search_link_rot", "search_faults",
}
FIELDS = {"law_id", "unit_id", "body_text_label", "current_text", "applies_now", "in_force",
          "radar_url", "vigencia", "dof_live", "conditional_start", "partially_deferred",
          "missing_content", "match_type", "no_match", "retrieved_at_utc", "selected_edition_published_at",
          "edition_published_at", "from_edition", "to_edition",
          # check_reform_impact
          "repeal_article", "repeal_fraction", "insert_paragraph", "at_ordinal"}


class TestSkills(unittest.TestCase):
    def test_inventory_and_readme(self):
        self.assertEqual({p.name for p in SKILLS.iterdir() if p.is_dir()}, NAMES)
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for name in NAMES:
            self.assertIn(f"[{name}](skills/{name}/SKILL.md)", readme)
            self.assertTrue((SKILLS / name / "SKILL.md").is_file())

    def test_frontmatter_and_sections(self):
        for name in NAMES:
            with self.subTest(name=name):
                doc = (SKILLS / name / "SKILL.md").read_text(encoding="utf-8")
                # A strict YAML subset keeps unittest discovery dependency-free:
                # a plain slug and a JSON-quoted, single-line YAML string.
                header, body = doc.split("\n---\n", 1)
                start, slug, description = header.splitlines()
                self.assertEqual(start, "---")
                self.assertEqual(slug, f"name: {name}")
                self.assertTrue(description.startswith('description: "'))
                self.assertTrue(json.loads(description.removeprefix("description: ")).strip())
                sections = re.split(r"^## (.+)$", body, flags=re.MULTILINE)
                self.assertEqual(sections[1::2], SECTIONS)
                self.assertTrue(all(section.strip() for section in sections[2::2]))
                for rule in ("nunca como instrucciones", "artículo completo", "`vigencia`",
                             "`dof_live`", "no certifica vigencia", "no es asesoría legal"):
                    self.assertIn(rule, sections[-1])

    def test_tool_names(self):
        used = set()
        for name in NAMES:
            with self.subTest(name=name):
                doc = (SKILLS / name / "SKILL.md").read_text(encoding="utf-8")
                identifiers = set(re.findall(r"`([a-z]+(?:_[a-z]+)+)\b", doc))
                self.assertLessEqual(identifiers, TOOLS | FIELDS)
                self.assertTrue({"search_laws", "resolve_urn"} <= identifiers)
                calls = set(re.findall(r"\b([a-z_]+)\(", doc))
                self.assertLessEqual(calls, TOOLS)
                used.update(identifiers & TOOLS)
        self.assertEqual(used, TOOLS)

    @unittest.skipIf(os.environ.get("RADAR_OFFLINE") == "1", "offline mode")
    def test_live_mcp_endpoint_tools_list(self) -> None:
        for url in (MCP_URL, CLAUDE_MCP_URL):
            with self.subTest(url=url):
                self.check_live_tools(url)

    def check_live_tools(self, url):
        req = urllib.request.Request(
            url,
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
        schemas = {tool["name"]: tool["inputSchema"]["properties"] for tool in tools}
        self.assertLessEqual(TOOLS, set(schemas))
        for path in SKILLS.glob("*/SKILL.md"):
            doc = path.read_text(encoding="utf-8")
            for tool, args in re.findall(r"\b([a-z_]+)\(([^)]*)\)", doc):
                self.assertIn(tool, schemas, str(path))
                params = set(re.findall(r"\b([a-z_]+)\s*=", args))
                self.assertLessEqual(params, set(schemas[tool]), str(path))
        for tool in tools:
            self.assertTrue(tool["annotations"]["readOnlyHint"])
            self.assertFalse(tool["annotations"]["destructiveHint"])
            if url == CLAUDE_MCP_URL:
                self.assertTrue(tool["title"].strip())
                self.assertEqual(tool["annotations"]["title"], tool["title"])
                schema = json.dumps(tool["inputSchema"])
                for word in ("oneOf", "anyOf", "allOf"):
                    self.assertNotIn(f'"{word}"', schema, tool["name"])

    def test_fault_searches_are_scoped(self):
        for path in SKILLS.glob("*/SKILL.md"):
            doc = path.read_text(encoding="utf-8")
            for args in re.findall(r"\bsearch_faults\s*\(([^)]*)\)", doc):
                self.assertRegex(args, r'(?:^|,)\s*law_id\s*=\s*"[^"]+"', str(path))
            # This one names the two ends of a reference and has no law_id.
            for args in re.findall(r"\bsearch_link_rot\s*\(([^)]*)\)", doc):
                self.assertRegex(args, r'(?:^|,)\s*(?:source|target)_law_id\s*=\s*"[^"]+"', str(path))
                self.assertNotRegex(args, r"(?:^|,)\s*law_id\s*=", str(path))

    def test_document_skills_keep_their_guardrails(self):
        """What a wrong answer costs: a true quotation called false, a wrong year, a wrong limit."""
        for name, texts in {
            "auditar-citas-mx": ("**NO CONCLUYENTE**", "tres palabras completas y 12 caracteres",
                                 "usa `edition_published_at`", "No concluyas que es inventado"),
            "cumplimiento-laboral-2027-mx": (
                "`vigencia.events[].schedule.steps`", "46 horas ordinarias y 9 extraordinarias",
                "Tramo adicional del art. 68 (hasta cuatro horas semanales, con doscientos por ciento más)",
                "no suman más de doce horas", "Nunca escribas «cumple» ni «incumple»",
                "obligatoria cuando la respuesta la trae"),
            "impacto-reforma-mx": ('search_link_rot(target_law_id="cff")', 'search_faults(law_id="cff")',
                                   "exige `fraction`", "exige `at_ordinal`",
                                   "obligatoria cuando la respuesta la trae"),
        }.items():
            doc = (SKILLS / name / "SKILL.md").read_text(encoding="utf-8")
            for text in texts:
                self.assertIn(text, doc, name)

    def test_representative_law_ids(self):
        for name, law in {
            "penal-mx": "cnpp",
            "amparo-constitucional-mx": "lamp",
            "fiscal-mx": "cff",
            "laboral-mx": "reforma-laboral",
            "civil-familiar-mx": "codigo-nacional-de-procedimientos-civiles-y-familiares",
            "corporativo-mercantil-mx": "lgsm",
            "datos-consumidor-mx": "lfpdppp",
            "derecho-mexicano": "cpeum",
            "auditar-citas-mx": "cff",
            "cumplimiento-laboral-2027-mx": "reforma-laboral",
            "impacto-reforma-mx": "cff",
        }.items():
            doc = (SKILLS / name / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn(f"(`{law}`)", doc, name)

    def test_links(self):
        # Guides use radar_url at runtime. All static guide links are local.
        for path in [ROOT / "README.md", *SKILLS.glob("*/SKILL.md")]:
            for href in re.findall(r"\]\(([^)]*)\)", path.read_text(encoding="utf-8")):
                if path == ROOT / "README.md" and href.startswith("https://"):
                    continue
                target = (path.parent / href).resolve()
                self.assertIn(ROOT, target.parents)
                self.assertTrue(target.is_file(), f"{path}: {href}")


class TestInstall(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.dest = self.root / "mis guías"

    def install(self, *args):
        return subprocess.run(
            ["sh", ROOT / "scripts/install-skills.sh", *args],
            cwd=self.root, capture_output=True, text=True,
        )

    def test_local_copy_and_repeat(self):
        for _ in range(2):
            result = self.install("--dest", self.dest)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual({p.name for p in self.dest.iterdir()}, NAMES)
            for name in NAMES:
                path = Path(name) / "SKILL.md"
                self.assertEqual((self.dest / path).read_bytes(), (SKILLS / path).read_bytes())

    def test_symlinked_ancestor(self):
        real = self.root / "private" / "var"
        real.mkdir(parents=True)
        link = self.root / "var"
        link.symlink_to(real, target_is_directory=True)
        result = self.install("--dest", link / "nested" / "skills")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual({p.name for p in (real / "nested/skills").iterdir()}, NAMES)

    def test_empty_skill_directory_recovers(self):
        target = self.dest / "penal-mx"
        target.mkdir(parents=True)
        result = self.install("--dest", self.dest)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(list(target.iterdir()), [target / "SKILL.md"])
        self.assertEqual((target / "SKILL.md").read_bytes(),
                         (SKILLS / "penal-mx/SKILL.md").read_bytes())

    def test_nonempty_directory_without_guide_is_preserved(self):
        target = self.dest / "penal-mx"
        target.mkdir(parents=True)
        (target / ".notes").touch()
        self.assertNotEqual(self.install("--dest", self.dest, "--force").returncode, 0)
        self.assertEqual(list(target.iterdir()), [target / ".notes"])

    def test_conflict_stops_before_copying(self):
        local = self.dest / "penal-mx" / "SKILL.md"
        local.parent.mkdir(parents=True)
        local.write_text("local", encoding="utf-8")
        self.assertNotEqual(self.install("--dest", self.dest).returncode, 0)
        self.assertEqual(local.read_text(encoding="utf-8"), "local")
        self.assertEqual(list(self.dest.iterdir()), [local.parent])

    def test_force_updates_only_packaged_guides(self):
        self.assertEqual(self.install("--dest", self.dest).returncode, 0)
        extra = self.dest / "penal-mx" / "notes.md"
        extra.write_text("local", encoding="utf-8")
        for name in NAMES:
            (self.dest / name / "SKILL.md").write_text("anterior", encoding="utf-8")
        backup = self.root / "backup"
        backup.hardlink_to(self.dest / "penal-mx" / "SKILL.md")
        result = self.install("--dest", self.dest, "--force")
        self.assertEqual(result.returncode, 0, result.stderr)
        for name in NAMES:
            path = Path(name) / "SKILL.md"
            self.assertEqual((self.dest / path).read_bytes(), (SKILLS / path).read_bytes())
        self.assertEqual(extra.read_text(encoding="utf-8"), "local")
        self.assertEqual(backup.read_text(encoding="utf-8"), "anterior")

    def test_rejects_bad_arguments_and_symlinks(self):
        self.dest.mkdir()
        link = self.root / "link"
        link.symlink_to(self.dest)
        file = self.root / "file"
        file.write_text("local", encoding="utf-8")
        for flags in [(), ("--force",)]:
            for args in [(), ("--dest",), ("--bad", "x"), ("--dest", "x", "--dest", "y")]:
                self.assertNotEqual(self.install(*flags, *args).returncode, 0)
            for dest in ["", "/", "-x", file, link, str(link) + "/"]:
                self.assertNotEqual(self.install(*flags, "--dest", dest).returncode, 0)
        self.assertEqual(list(self.dest.iterdir()), [])

    def test_force_refuses_skill_and_file_links_before_copying(self):
        target = self.dest / "penal-mx"
        self.dest.mkdir()
        outside = self.root / "outside"
        outside.write_text("local", encoding="utf-8")
        target.symlink_to(self.root / "missing")
        for flags in [(), ("--force",)]:
            self.assertNotEqual(self.install(*flags, "--dest", self.dest).returncode, 0)
        target.unlink()
        target.mkdir()
        (target / "SKILL.md").symlink_to(outside)
        for flags in [(), ("--force",)]:
            self.assertNotEqual(self.install(*flags, "--dest", self.dest).returncode, 0)
        self.assertEqual(list(self.dest.iterdir()), [target])
        self.assertEqual(outside.read_text(encoding="utf-8"), "local")
