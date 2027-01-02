# Radar Normativo MX: Plugin MCP para Claude, Gemini, Codex y Cursor

Consulta la legislación mexicana con el servidor público de solo lectura de [Radar Normativo MX](https://radar-normativo.com.mx/).

El [registro v2026.12.23-registry](https://mcp.radar-normativo.com.mx/v1/capabilities) del 23 de diciembre de 2026 contiene

- **824** ordenamientos federales y estatales en el registro (constituciones, códigos, leyes y reglamentos)
- **304,132** artículos y transitorios
- **835,714** nodos sub-artículo
- **152,676** remisiones textuales automatizadas
- **17,878** ediciones históricas en **733 de 824** ordenamientos

Las remisiones son menciones textuales automatizadas sin validación como dependencias jurídicas. La verificación SHA-256 comprueba la coincidencia con esta copia fechada. No acredita autenticidad oficial ni vigencia.

Direcciones remotas (Streamable HTTP, sin autenticación, solo lectura):

- Claude: `https://mcp.radar-normativo.com.mx/mcp/claude`
- Otros clientes: `https://mcp.radar-normativo.com.mx/mcp`

Las dos consultan los mismos datos con las mismas quince herramientas.

## Cobertura y límites

- **Texto consolidado.** Cada ley trae la fecha de su edición. Las alertas de vigencia se revisaron hasta el **11 de diciembre de 2026**.
- **DOF.** `dof_live` añade los decretos federales publicados después de cada edición. Su fecha de revisión (`last_checked_utc`) es otra y más reciente que la de las alertas.
- **Fuera del servicio.** Jurisprudencia y tesis, sentencias de amparo, fallos de la Corte IDH, normas oficiales mexicanas y periódicos oficiales de los estados.
- **Uso.** Es una herramienta documental. No da asesoría legal, no dictamina cumplimiento y no certifica vigencia. No envíes datos personales ni documentos reservados.

---

## Instalación rápida

### Claude.ai y Claude Desktop

1. Abre [Conectores](https://claude.ai/customize/connectors).
2. Elige **Add** y después **Add custom connector**.
3. Pega `https://mcp.radar-normativo.com.mx/mcp/claude` y confirma. No pide iniciar sesión.

El plan Free admite un conector personalizado. En Team y Enterprise lo agrega una persona propietaria en la configuración de la organización.

### Claude Cowork

1. En la barra lateral abre **Customize** y luego **Plugins**.
2. Elige **Add marketplace** y escribe `CoyStan/radar-normativo-mcp`.
3. Instala **radar-normativo-mx** y conecta Radar en la pestaña **Connectors** del plugin.

### Claude Code

```bash
claude plugin marketplace add CoyStan/radar-normativo-mcp
claude plugin install radar-normativo-mx@radar-normativo-mx
```

El conector solo aporta las quince herramientas. El plugin las incluye y añade las once guías de trabajo. Para conectar solo el servidor usa este comando.

```bash
claude mcp add --transport http radar-normativo-mx https://mcp.radar-normativo.com.mx/mcp/claude
```

### Google Gemini CLI

Google anunció la [transición a Antigravity CLI](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/). Este comando corresponde a Gemini CLI. Si ya migraste, revisa la configuración MCP del nuevo cliente.

```bash
gemini extensions install https://github.com/CoyStan/radar-normativo-mcp
```
*(Instala automáticamente `gemini-extension.json` y el contexto `GEMINI.md`.)*

### OpenAI Codex CLI
```bash
codex mcp add radar-normativo-mx --url https://mcp.radar-normativo.com.mx/mcp
```

### Cursor y GitHub Copilot CLI

En Cursor usa `.cursor/mcp.json` para el proyecto o `~/.cursor/mcp.json` para tu usuario. En [Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-mcp-servers) usa `.mcp.json` en el proyecto. Si ya tienes servidores, agrega solo la entrada de Radar al mapa existente y conserva las demás.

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

### VS Code

En [VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration) usa `.vscode/mcp.json` y agrega la entrada al mapa `"servers"`.

```json
{
  "servers": {
    "radar-normativo-mx": {
      "type": "http",
      "url": "https://mcp.radar-normativo.com.mx/mcp"
    }
  }
}
```

---

## Skills por materia para tu agente

Conecta primero el MCP. Cada guía ayuda al agente a elegir la norma, comprobar la edición y citar el artículo con un enlace a Radar. El plugin de Claude ya incluye las once. Las tres últimas trabajan sobre un documento que tú entregas.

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
| [auditar-citas-mx](skills/auditar-citas-mx/SKILL.md) | Las citas de una demanda, contrato o dictamen, una por una |
| [cumplimiento-laboral-2027-mx](skills/cumplimiento-laboral-2027-mx/SKILL.md) | Horarios, tiempo extra y registro de jornada frente a las reglas de 2027 |
| [impacto-reforma-mx](skills/impacto-reforma-mx/SKILL.md) | Las remisiones que afecta un proyecto de decreto |

### Instalación en una línea

Desde una carpeta sin otro clon, con Git y una terminal POSIX, instala las guías para Codex.

```sh
git clone --depth 1 https://github.com/CoyStan/radar-normativo-mcp.git && sh radar-normativo-mcp/scripts/install-skills.sh --dest ~/.agents/skills
```

Si ya tienes el repositorio, ejecuta `sh scripts/install-skills.sh --dest ~/.agents/skills` desde su raíz. Si tu instalación de Codex usa `~/.codex/skills`, conserva ese destino. Para Claude Code, Cursor o Gemini CLI usa `~/.claude/skills`, `~/.cursor/skills` o `~/.gemini/skills`, respectivamente.

Solo Git accede a la red. El [instalador](scripts/install-skills.sh) copia los archivos `SKILL.md` y conserva la configuración MCP. Puedes repetirlo con copias idénticas. Si encuentra una guía distinta con el mismo nombre, se detiene antes de copiar. Para actualizar, revisa las diferencias, respalda tus cambios y añade `--force` al comando del instalador. Solo se reemplazan los archivos `SKILL.md` del paquete.

## Qué incluye este repositorio

| Archivo | Propósito |
| --- | --- |
| `gemini-extension.json` + `GEMINI.md` | Extensión de Radar Normativo MX para Gemini CLI |
| `.claude-plugin/plugin.json` + `.claude-plugin/marketplace.json` + `.mcp.json` | Plugin y marketplace para Claude Code y Claude Cowork |
| `skills/` y `scripts/install-skills.sh` | Once guías de consulta e instalador local |
| `server.json` | Manifiesto para el registro oficial `registry.modelcontextprotocol.io` |
| `SUBMISSION_KIT.md` | Guía lista para enviar a `claude.ai/directory/manage`, Gemini Connected Apps, Smithery, Glama y PulseMCP |

## English summary

Read-only connector and plugin for Mexican federal and state legislation. Claude uses `https://mcp.radar-normativo.com.mx/mcp/claude`. Gemini CLI, Codex, Cursor and VS Code use `https://mcp.radar-normativo.com.mx/mcp`. Covers 824 Mexican federal and state instruments, 17,878 historical editions across 733 instruments, SHA-256 checks against dated copies, automated textual references, and reform impact simulation. Curated validity alerts run to 2026-12-11, with later federal decrees from the official gazette. It does not contain case law, amparo rulings or state gazettes, and it is not legal advice.

## Aviso legal

Radar Normativo MX es una herramienta de referencia documental automatizada. Sus resultados no constituyen asesoría legal, dictamen de cumplimiento ni certificación oficial de vigencia. Consulta siempre las publicaciones oficiales en el Diario Oficial de la Federación y periódicos oficiales estatales.

- Privacidad: https://radar-normativo.com.mx/privacidad.html
- Términos: https://radar-normativo.com.mx/terminos.html
- Sitio principal: https://radar-normativo.com.mx/?view=construye
