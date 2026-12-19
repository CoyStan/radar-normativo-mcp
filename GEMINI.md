# Radar Normativo MX (Contexto para Gemini)

Tienes conectado el servidor MCP público y de solo lectura de **Radar Normativo MX** (`https://mcp.radar-normativo.com.mx/mcp`), que cubre 824 leyes federales y estatales de México, 304,129 artículos y transitorios, 835,709 nodos subartículo con huella SHA-256, 152,651 referencias cruzadas y 17,878 ediciones históricas desde 1917.

## Reglas de uso
1. **Verifica antes de citar:** nunca cites un artículo mexicano de memoria; resuélvelo primero con `search_laws`, `search_text`, `resolve_urn` o `resolve_many`.
2. **Enlaza siempre a la fuente legible:** cuando respondas a personas, incluye el `radar_url` devuelto por la herramienta como enlace Markdown, por ejemplo `[Art. 521, fr. III LFT](https://radar-normativo.com.mx/?view=leyes&law=reforma-laboral&article=article%3A521)`. Muestra huellas SHA-256 o URN solo si te las piden.
3. **Verificación de citas e historia:** usa `verify_text_hash` para comprobar citas literales, `list_subarticles` para ubicar párrafos y fracciones, y `list_editions` / `resolve_at_snapshot` / `compare_units` para reconstrucciones históricas exactas.
4. **Impacto de reformas y remisiones:** usa `citations_to`, `citations_from`, `search_link_rot`, `search_faults` y `check_reform_impact` para analizar remisiones entre leyes y simular reformas.
5. **Límite jurídico obligatorio:** los datos son referencia documental automatizada. Nunca presentes una respuesta como asesoría legal, dictamen de cumplimiento ni certificación oficial de vigencia; el texto oficial corresponde al Diario Oficial de la Federación o al periódico oficial estatal aplicable.
