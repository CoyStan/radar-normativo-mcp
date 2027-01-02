# Kit de envío a directorios (Claude, Gemini, MCP Registry y directorios abiertos)

Todos los campos siguientes están verificados contra la infraestructura viva de **Radar Normativo MX** (`https://mcp.radar-normativo.com.mx/mcp`).

## Metadatos comunes (copiar y pegar)

- **Nombre:** `Radar Normativo MX`
- **URL para Claude (Streamable HTTP):** `https://mcp.radar-normativo.com.mx/mcp/claude`
- **URL para los demás directorios:** `https://mcp.radar-normativo.com.mx/mcp`
- **OpenAPI / REST:** `https://mcp.radar-normativo.com.mx/v1/openapi.json`
- **Autenticación:** `None` (servidor público de solo lectura, sin cuentas de usuario ni datos personales)
- **Sitio web:** `https://radar-normativo.com.mx/?view=construye`
- **Política de privacidad:** `https://radar-normativo.com.mx/privacidad.html`
- **Términos de uso:** `https://radar-normativo.com.mx/terminos.html`
- **Ícono vectorial (SVG):** `https://radar-normativo.com.mx/favicon.svg`
- **Tarjeta social (PNG):** `https://radar-normativo.com.mx/social-card.png`
- **Contacto de soporte:** `hello@palari.io`
- **Repositorio del plugin:** `https://github.com/CoyStan/radar-normativo-mcp`
- **Resumen corto (<= 200 caracteres, ES):**
  `Consulta y verifica 824 leyes federales y estatales de México, 17,878 ediciones desde 1917, huellas SHA-256, citas cruzadas y simulación de reformas.`
- **Short summary (<= 200 chars, EN):**
  `Query and verify 824 Mexican federal and state laws, 17,878 historical editions since 1917, SHA-256 text hashes, cross-citations, and reform impact simulation.`

---

## 1. Claude: conector y plugin

Los dos envíos salen de la misma cuenta en **[claude.ai/directory/manage](https://claude.ai/directory/manage)**. Se requiere un plan Pro, Max, Ultra, Team o Enterprise. Primero va el conector y después el plugin, para vincular las dos fichas.

Los datos marcados **PENDIENTE** los decide o los comprueba la persona titular de la cuenta el día del envío. Ninguno se confirma por adelantado.

### Antes de abrir el portal

- [ ] `/mcp/claude` responde y `service/check.py` pasa en el servidor público.
- [ ] La política de privacidad y los términos ya publicados mencionan `/mcp/claude` y los límites reales.
- [ ] Las quince herramientas se ejecutaron desde Claude con un conector personalizado.
- [ ] La cuenta de GitHub conectada a claude.ai, en la misma organización que envía, puede hacer push a `CoyStan/radar-normativo-mcp`.
- [ ] `claude plugin validate --profile directory --strict .` pasa en la etiqueta que se envía.

### Conector remoto

En **Submit new** elige **MCP connector**.

| Paso del portal | Campo | Valor |
| --- | --- | --- |
| 1. Connection | URL | `https://mcp.radar-normativo.com.mx/mcp/claude` |
| 1. Connection | Users connect to different URLs | No |
| 2. Tools | Herramientas | 15, todas de solo lectura, con `title`. Se sincronizan solas. Sin prompts ni resources |
| 3. Listing | Server name (100) | `Radar Normativo MX` |
| 3. Listing | One-liner (200) | `Read Mexican federal and state laws article by article, check citations against dated texts and trace which articles a reform affects.` |
| 3. Listing | Description (2,000) | El texto de abajo |
| 3. Listing | Categories (1 a 5) | **PENDIENTE**: elige en la lista del portal la de temas legales y, si existe, la de investigación o consulta |
| 3. Listing | Documentation | `https://github.com/CoyStan/radar-normativo-mcp#readme` |
| 3. Listing | Privacy policy | `https://radar-normativo.com.mx/privacidad.html` |
| 3. Listing | Support contact | `hello@palari.io` |
| 3. Listing | Icon | `.claude-plugin/icon.png` (512 x 512) o `https://radar-normativo.com.mx/favicon.svg` |
| 3. Listing | Slug (permanente) | `radar-normativo-mx` |
| 4. Use cases | Primary use cases | Los cuatro casos de abajo |
| 4. Use cases | Prerequisites | `None. No Radar account, API key or paid plan is needed.` |
| 4. Use cases | Reads or writes | `Reads data` |
| 5. Company | Company name | `Quetzali Ramírez Guillén` |
| 5. Company | Company website | `https://radar-normativo.com.mx` |
| 5. Company | Primary contact for review | `Quetzali Ramírez Guillén` (`hello@palari.io`) |
| 6. Authentication | Authentication requirement | `None` |
| 7. Data handling | Underlying API | **PENDIENTE**. Propuesta: `Our own API`. El dominio y los datos servidos son de Radar |
| 7. Data handling | Personal health data | **PENDIENTE**. Propuesta: `No`. Solo textos legales públicos |
| 7. Data handling | Sponsored content | **PENDIENTE**. Propuesta: `No` |
| 8. Test & launch | Every tool was run | **PENDIENTE**: confirma solo después de la prueba con clientes reales |
| 9. Compliance | Siete confirmaciones | **PENDIENTE**: la tabla de abajo |
| 10. Review and submit | Avisos de calidad | Léelos antes de enviar. El equipo de revisión también los ve |

**Description:**

> Radar Normativo MX gives Claude read-only access to 824 Mexican laws: 475 federal instruments and 349 from the 32 states. Claude can find a law, read an article with its notices on entry into force, compare dated editions, check a quotation against the text and list the articles that cite another one.
>
> Answers that return a provision carry the date of its edition, the time of retrieval and a link to the article. When an edition or an article is not found, the answer says so. Curated validity alerts run to 11 December 2026. Later federal decrees come from the Diario Oficial de la Federación, with the time of the last check.
>
> It does not contain case law, amparo rulings, Inter-American Court judgments, official standards (NOMs) or state gazettes. References between laws are automated textual matches. This is a documentary reference for review by a professional. It is not legal advice and does not certify that a provision is in force. No account is needed, and users should not send personal data.

**Casos de uso para revisión:**

1. *«Lee el artículo 59 de la Ley Federal del Trabajo y dime qué jornada semanal corresponde a 2027. Incluye la fecha de la edición y el enlace.»* Debe responder 46 horas, no 40.
2. *«Compara el artículo 17 de la Constitución el 1 de enero de 2017 con su texto consolidado actual.»*
3. *«Simula derogar el artículo 17-H Bis del Código Fiscal de la Federación y lista los artículos con remisiones afectadas.»*
4. *«¿Esta frase aparece en el artículo 646 del Código Civil Federal? "La mayor edad comienza a los dieciocho años cumplidos."»*

**Confirmaciones del conector.** La evidencia ayuda a decidir. La casilla la marca la persona titular.

| Tema | Evidencia | Estado |
| --- | --- | --- |
| Directory guidelines | Política del directorio, versión del 27 de octubre de 2026 | PENDIENTE |
| First-party API usage | El servidor consulta su propia copia fechada. El dominio es de Radar | PENDIENTE |
| Financial transactions | No hay pagos ni transferencias | PENDIENTE |
| AI media generation | No genera imágenes, video ni audio | PENDIENTE |
| Prompt injection | Las descripciones no dan órdenes y el texto legal se entrega como dato | PENDIENTE |
| Conversation data collection | No se guardan consultas, textos ni conversaciones | PENDIENTE |
| Public documentation | README público de este repositorio | PENDIENTE |

El uso legal es de alto riesgo para la política de Anthropic. La ficha, las guías y cada respuesta dicen que es una referencia documental y que la revisión corresponde a una persona profesional.

### Plugin

En **Submit new** elige **Plugin bundle**.

| Paso del portal | Campo | Valor |
| --- | --- | --- |
| Source | Repository | `https://github.com/CoyStan/radar-normativo-mcp` |
| Source | Plugin path | Vacío. El plugin está en la raíz |
| Source | Branch or tag | `v1.2.0` |
| Source | Validate | Ejecútalo y corrige lo que marque como **Blocking** o **Will be refused** |
| Listing details | Nombre y descripción | Se leen de `plugin.json` y del README |
| Data handling | Reads or stores personal data | **PENDIENTE**. Propuesta: `No`. Las guías piden enviar a Radar solo la referencia legal y el pasaje de ley citado. El documento lo lee Claude en la conversación |
| Data handling | Sends data to other services | **PENDIENTE**. Propuesta: `No`. Solo al conector declarado |
| Data handling | How long it keeps data | **PENDIENTE**. Propuesta: `It keeps none`. El servidor descarta cada consulta al responder. El contador por IP cubre un minuto y los totales agregados, 24 horas |
| Data handling | Intended for people under 18 | **PENDIENTE**. Propuesta: `No` |
| Compliance | Contact email | **PENDIENTE**: el mismo contacto del conector |
| Compliance | Cuatro confirmaciones | **PENDIENTE**: las lee y las marca la persona titular |
| Review and submit | How new versions reach the directory | `Scheduled check only`. La etiqueta no se mueve sola |
| Review and submit | Auto-publish passing versions | Apagado |

Vincula la ficha con la del conector. Las dos usan la misma URL, así que una persona con ambos ve un solo grupo de herramientas.

### Publicar después de la aprobación

La aprobación no publica nada. Cada ficha queda fuera del directorio hasta este paso.

1. Abre el conector en **Submissions** y selecciona **Publish**. Si no aparece, lo hace una persona Owner o con permiso **Directory**.
2. Abre el plugin y selecciona **Publish** en la primera versión que pase. El portal comprueba otra vez que tu cuenta de GitHub puede hacer push.
3. Instala las dos fichas desde el directorio con otra cuenta y repite el caso de uso 1.

### Versiones siguientes

El directorio sigue la etiqueta `v1.2.0`, que no cambia de commit. Para publicar la 1.2.1:

1. Sube `version` en `plugin.json`, en los dos lugares de `marketplace.json` y en `gemini-extension.json`. No reutilices un número ni muevas una etiqueta.
2. Crea la etiqueta `v1.2.1` y espera a que pase CI.
3. En el portal, en **Settings** del plugin, cambia **Tracked branch or tag** a `v1.2.1` y guarda. No se puede cambiar mientras el plugin está en revisión.
4. Cuando pase, selecciona **Publish**.

Avisa a Anthropic si cambian las herramientas, sus descripciones, el tratamiento de datos o la URL.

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

`io.github.CoyStan/radar-normativo-mx` versión `1.0.0` está publicado y activo desde el 19 de diciembre de 2026 con la URL general `/mcp`. La versión 1.2.0 del plugin no cambia [`server.json`](./server.json), así que no hay que volver a publicarlo. Si cambia ese archivo, sube su versión y usa `mcp-publisher validate`, `login github` y `publish`.

Verificación posterior:
```bash
curl "https://registry.modelcontextprotocol.io/v0/servers?search=io.github.CoyStan/radar-normativo-mx"
```

---

## 4. Directorios abiertos de MCP (1 minuto cada uno)

- **Smithery:** https://smithery.ai/new -> elegir servidor remoto HTTP `https://mcp.radar-normativo.com.mx/mcp` y enlazar `https://github.com/CoyStan/radar-normativo-mcp`.
- **Glama:** https://glama.ai/mcp/servers -> **Add Server** con `https://github.com/CoyStan/radar-normativo-mcp`.
- **PulseMCP:** https://www.pulsemcp.com/submit -> enviar URL `https://mcp.radar-normativo.com.mx/mcp` y repositorio `https://github.com/CoyStan/radar-normativo-mcp`.

---

## 5. Lista de skills jurídicas de Lawve AI

La lista [awesome-legal-skills](https://github.com/lawve-ai/awesome-legal-skills) recibe propuestas en https://lawve.ai/new/skill, no por pull request. Envía primero `auditar-citas-mx` e indica que necesita el conector de Radar.
