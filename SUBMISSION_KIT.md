# Kit de envío a directorios (Claude, Gemini, MCP Registry y directorios abiertos)

Todos los campos siguientes están verificados contra la infraestructura viva de **Radar Normativo MX** (`https://mcp.radar-normativo.com.mx/mcp`).

## Metadatos comunes (copiar y pegar)

- **Nombre:** `Radar Normativo MX`
- **URL del servidor MCP (Streamable HTTP):** `https://mcp.radar-normativo.com.mx/mcp`
- **OpenAPI / REST:** `https://mcp.radar-normativo.com.mx/openapi.json`
- **Autenticación:** `None` (servidor público de solo lectura, sin cuentas de usuario ni datos personales)
- **Sitio web:** `https://radar-normativo.com.mx/?view=construye`
- **Política de privacidad:** `https://radar-normativo.com.mx/privacidad.html`
- **Términos de uso:** `https://radar-normativo.com.mx/terminos.html`
- **Ícono vectorial (SVG):** `https://radar-normativo.com.mx/favicon.svg`
- **Tarjeta social (PNG):** `https://radar-normativo.com.mx/social-card.png`
- **Repositorio del plugin:** `https://github.com/CoyStan/radar-normativo-mcp`
- **Resumen corto (<= 200 caracteres, ES):**
  `Consulta y verifica 824 leyes federales y estatales de México, 17,878 ediciones desde 1917, huellas SHA-256, citas cruzadas y simulación de reformas.`
- **Short summary (<= 200 chars, EN):**
  `Query and verify 824 Mexican federal and state laws, 17,878 historical editions since 1917, SHA-256 text hashes, cross-citations, and reform impact simulation.`

---

## 1. Anthropic Claude Connectors Directory (`claude.ai` y Claude Desktop)

1. Abrir **[https://claude.ai/directory/manage](https://claude.ai/directory/manage)**.
2. Crear un nuevo conector remoto apuntando a `https://mcp.radar-normativo.com.mx/mcp` (Streamable HTTP, sin autenticación).
3. Pegar los metadatos comunes de arriba (incluyendo `privacidad.html` y `terminos.html`).
4. **Prompts de prueba para revisores:**
   - *«Usa Radar Normativo MX para obtener el texto vigente de la fracción III del artículo 521 de la Ley Federal del Trabajo y cita el enlace a Radar.»*
   - *«Compara el artículo 17 de la Constitución Mexicana el 1 de enero de 2017 contra su texto vigente usando Radar Normativo MX.»*
   - *«Simula el impacto de derogar el artículo 17-H Bis del Código Fiscal de la Federación y lista los artículos que quedarían con citas afectadas.»*

*(Para pruebas inmediatas en tu propia cuenta antes de la aprobación pública: en `claude.ai` ir a **Settings > Connectors > Add custom connector** y pegar `https://mcp.radar-normativo.com.mx/mcp`.)*

---

## 2. Google Gemini (Gemini CLI + Gemini Web Connected Apps)

### Gemini CLI (disponible de inmediato)
```bash
gemini extensions install https://github.com/CoyStan/radar-normativo-mcp
```

### Gemini Web / Google Connected Apps (`gemini.google.com`)
1. Abrir **[https://gemini.google.com](https://gemini.google.com)** -> **Settings / Connected Apps (Developer Mode)** o Google Connected Console.
2. Registrar el endpoint remoto Streamable HTTP: `https://mcp.radar-normativo.com.mx/mcp` (solo lectura, todas las herramientas con `readOnlyHint: true`, `destructiveHint: false`).
3. Usar los mismos prompts de prueba y enlaces de privacidad/términos de arriba.

---

## 3. Official Model Context Protocol Registry (`registry.modelcontextprotocol.io`)

El archivo [`server.json`](./server.json) en la raíz de este repositorio ya cumple con el esquema `2025-12-11` del registro oficial. Para publicarlo con tu cuenta de GitHub (`CoyStan`):

```bash
git clone https://github.com/CoyStan/radar-normativo-mcp
cd radar-normativo-mcp
curl -fsSL https://github.com/modelcontextprotocol/registry/releases/latest/download/mcp-publisher_linux_amd64.tar.gz | tar -xz
./mcp-publisher validate
./mcp-publisher login github
./mcp-publisher publish
```

Verificación posterior:
```bash
curl "https://registry.modelcontextprotocol.io/v0/servers?search=io.github.CoyStan/radar-normativo-mx"
```

---

## 4. Directorios abiertos de MCP (1 minuto cada uno)

- **Smithery:** https://smithery.ai/new -> elegir servidor remoto HTTP `https://mcp.radar-normativo.com.mx/mcp` y enlazar `https://github.com/CoyStan/radar-normativo-mcp`.
- **Glama:** https://glama.ai/mcp/servers -> **Add Server** con `https://github.com/CoyStan/radar-normativo-mcp`.
- **PulseMCP:** https://www.pulsemcp.com/submit -> enviar URL `https://mcp.radar-normativo.com.mx/mcp` y repositorio `https://github.com/CoyStan/radar-normativo-mcp`.
