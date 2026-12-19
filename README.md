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

**Opción 2 (plugin completo con el skill `derecho-mexicano`):**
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

## Qué incluye este repositorio

| Archivo | Propósito |
| --- | --- |
| `gemini-extension.json` + `GEMINI.md` | Extensión oficial para Google Gemini CLI |
| `.claude-plugin/plugin.json` + `.claude-plugin/marketplace.json` + `.mcp.json` | Plugin y marketplace ligero para Claude Code |
| `skills/derecho-mexicano/SKILL.md` | Skill reutilizable para consultar y verificar leyes mexicanas con enlaces a Radar |
| `server.json` | Manifiesto para el registro oficial `registry.modelcontextprotocol.io` |
| `SUBMISSION_KIT.md` | Guía lista para enviar a `claude.ai/directory/manage`, Gemini Connected Apps, Smithery, Glama y PulseMCP |

## English summary

Lightweight, zero-bloat plugin and extension package connecting **Claude Code**, **Claude.ai / Claude Desktop**, **Google Gemini CLI**, **Gemini Connected Apps**, **OpenAI Codex**, **Cursor**, and **VS Code** to the public read-only **Radar Normativo MX** remote MCP server (`https://mcp.radar-normativo.com.mx/mcp`). Covers 824 Mexican federal and state laws, 17,878 historical editions since 1917, SHA-256 text verification, citation graphs, and reform impact simulation.

## Aviso legal

Radar Normativo MX es una herramienta de referencia documental automatizada. Sus resultados no constituyen asesoría legal, dictamen de cumplimiento ni certificación oficial de vigencia. Consulta siempre las publicaciones oficiales en el Diario Oficial de la Federación y periódicos oficiales estatales.

- Privacidad: https://radar-normativo.com.mx/privacidad.html
- Términos: https://radar-normativo.com.mx/terminos.html
- Sitio principal: https://radar-normativo.com.mx/?view=construye
