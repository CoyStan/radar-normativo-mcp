# Radar Normativo MX: Plugin MCP para Claude, Gemini, Codex y Cursor

Conecta tu asistente de IA en segundos al registro público y de solo lectura de **legislación federal y estatal de México** de [Radar Normativo MX](https://radar-normativo.com.mx/):

- **824** leyes federales y estatales vigentes en el registro
- **304,129** artículos y transitorios
- **835,709** nodos subartículo con verificación criptográfica SHA-256
- **17,878** ediciones históricas (reconstrucción por fecha desde 1917)
- **152,651** referencias cruzadas entre leyes y simulador determinístico de impacto de reformas

Endpoint remoto (Streamable HTTP, sin autenticación, solo lectura):
`https://mcp.radar-normativo.com.mx/mcp`

---

## Instalación rápida

### Claude Code
**Opción 1 (un comando):**
```bash
claude mcp add --transport http radar-normativo-mx https://mcp.radar-normativo.com.mx/mcp
```

**Opción 2 (plugin completo con las ocho guías):**
```text
/plugin marketplace add CoyStan/radar-normativo-mcp
/plugin install radar-normativo-mx
```

### Claude.ai y Claude Desktop
1. Abre **Settings -> Connectors -> Add custom connector**.
2. Pega la URL: `https://mcp.radar-normativo.com.mx/mcp` (sin autenticación).

### Google Gemini CLI
```bash
gemini extensions install https://github.com/CoyStan/radar-normativo-mcp
```
*(Instala automáticamente `gemini-extension.json` y el contexto `GEMINI.md`.)*

### OpenAI Codex CLI
```bash
codex mcp add radar-normativo-mx --url https://mcp.radar-normativo.com.mx/mcp
```

### Cursor / VS Code / clientes JSON estándar
Agrega este bloque en tu `.mcp.json` o configuración MCP:
```json
{
  "mcpServers": {
    "radar-normativo-mx": {
      "type": "http",
      "url": "https://mcp.radar-normativo.com.mx/mcp"
    }
  }
}
```

---

## Skills por materia para tu agente

Conecta primero el MCP. Cada guía ayuda al agente a elegir la norma, comprobar la edición y citar el artículo con un enlace a Radar. El plugin de Claude Code ya incluye las ocho.

| Skill | Qué consultar |
| --- | --- |
| [derecho-mexicano](skills/derecho-mexicano/SKILL.md) | Citas, ediciones históricas, remisiones y reformas |
| [laboral-mx](skills/laboral-mx/SKILL.md) | Despido, finiquito, jornada, conciliación y REPSE |
| [fiscal-mx](skills/fiscal-mx/SKILL.md) | Devoluciones, caducidad, CFDI y revocación |
| [amparo-constitucional-mx](skills/amparo-constitucional-mx/SKILL.md) | Interés, plazos, suspensión, revisión e invalidez |
| [penal-mx](skills/penal-mx/SKILL.md) | Audiencia inicial, cautelares y prueba ilícita |
| [civil-familiar-mx](skills/civil-familiar-mx/SKILL.md) | Contratos, divorcio y alimentos por entidad |
| [corporativo-mercantil-mx](skills/corporativo-mercantil-mx/SKILL.md) | Sociedades, asambleas, pagarés y arbitraje |
| [datos-consumidor-mx](skills/datos-consumidor-mx/SKILL.md) | Derechos ARCO, avisos, PROFECO y garantías |

### Instalación en una línea

Desde una carpeta sin otro clon, con Git y una terminal POSIX, instala las guías para Codex.

```sh
git clone --depth 1 https://github.com/CoyStan/radar-normativo-mcp.git && sh radar-normativo-mcp/scripts/install-skills.sh --dest ~/.codex/skills
```

Si ya tienes el repositorio, ejecuta `sh scripts/install-skills.sh --dest ~/.codex/skills` desde su raíz. Para Claude Code o Cursor usa `~/.claude/skills` o `~/.cursor/skills` como destino.

Solo Git accede a la red. El [instalador](scripts/install-skills.sh) copia los archivos `SKILL.md` y conserva la configuración MCP. Puedes repetirlo con copias idénticas. Si encuentra una guía distinta con el mismo nombre, se detiene antes de copiar. Para actualizar, revisa las diferencias, respalda tus cambios y añade `--force` al comando del instalador. Solo se reemplazan los archivos `SKILL.md` del paquete.

## Qué incluye este repositorio

| Archivo | Propósito |
| --- | --- |
| `gemini-extension.json` + `GEMINI.md` | Extensión oficial para Google Gemini CLI |
| `.claude-plugin/plugin.json` + `.claude-plugin/marketplace.json` + `.mcp.json` | Plugin y marketplace ligero para Claude Code |
| `skills/` y `scripts/install-skills.sh` | Ocho guías de consulta e instalador local |
| `server.json` | Manifiesto para el registro oficial `registry.modelcontextprotocol.io` |
| `SUBMISSION_KIT.md` | Guía lista para enviar a `claude.ai/directory/manage`, Gemini Connected Apps, Smithery, Glama y PulseMCP |

## English summary

Lightweight, zero-bloat plugin and extension package connecting **Claude Code**, **Claude.ai / Claude Desktop**, **Google Gemini CLI**, **Gemini Connected Apps**, **OpenAI Codex**, **Cursor**, and **VS Code** to the public read-only **Radar Normativo MX** remote MCP server (`https://mcp.radar-normativo.com.mx/mcp`). Covers 824 Mexican federal and state laws, 17,878 historical editions since 1917, SHA-256 text verification, citation graphs, and reform impact simulation.

## Aviso legal

Radar Normativo MX es una herramienta de referencia documental automatizada. Sus resultados no constituyen asesoría legal, dictamen de cumplimiento ni certificación oficial de vigencia. Consulta siempre las publicaciones oficiales en el Diario Oficial de la Federación y periódicos oficiales estatales.

- Privacidad: https://radar-normativo.com.mx/privacidad.html
- Términos: https://radar-normativo.com.mx/terminos.html
- Sitio principal: https://radar-normativo.com.mx/?view=construye
