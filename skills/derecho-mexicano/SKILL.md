---
name: derecho-mexicano
description: Consulta, verifica y analiza legislación federal y estatal de México mediante el servidor MCP de Radar Normativo MX (824 leyes, 17,878 ediciones históricas desde 1917, verificación SHA-256, grafo de citas y simulación de reformas).
---

# Verificación de Legislación Mexicana (Radar Normativo MX)

Usa este skill siempre que el usuario pregunte por leyes federales o estatales de México, pida verificar una cita literal, reconstruir texto histórico, rastrear referencias cruzadas o simular el impacto de una reforma.

## Flujo recomendado de herramientas MCP

1. **Ubicar la ley y el artículo:**
   - Usa `search_laws` para obtener el `law_id` oficial (por ejemplo `cpeum`, `reforma-laboral`, `cff`, `lisr`).
   - Usa `search_text` para buscar conceptos o frases exactas dentro de una o varias leyes.
   - Usa `resolve_urn` (o `resolve_many` para varios artículos a la vez) para leer el texto oficial vigente y su fecha de edición.
2. **Descomponer y verificar citas literales:**
   - Usa `list_subarticles` para inspeccionar apartados, fracciones, incisos y párrafos exactos.
   - Usa `verify_text_hash` para confirmar si una cita coincide exactamente o de forma normalizada contra la huella SHA-256 oficial.
   - Usa `find_relocated_nodes` para detectar si un texto aparece reubicado o duplicado en otros artículos o leyes.
3. **Historia legislativa:**
   - Usa `list_editions` para listar ediciones publicadas.
   - Usa `resolve_at_snapshot` para reconstruir cómo decía un artículo en una fecha exacta (desde 1917).
   - Usa `compare_units` para comparar dos ediciones o dos disposiciones.
4. **Referencias, defectos y simulación de reformas:**
   - Usa `citations_to` y `citations_from` para consultar quién cita a un artículo y a quién cita este.
   - Usa `search_faults` y `search_link_rot` para localizar defectos documentados y remisiones desplazadas.
   - Usa `check_reform_impact` para simular derogaciones o inserciones de párrafos y obtener un `receipt_id` determinístico.

## Estilo de respuesta y límite legal

- Cita siempre `radar_url` como enlace Markdown legible (por ejemplo `[Art. 17 CPEUM](https://radar-normativo.com.mx/?view=leyes&law=cpeum&article=article%3A17)`).
- Muestra huellas SHA-256 o URN técnicos solo si el usuario los solicita explícitamente.
- Recuerda cuando sea pertinente que el registro es una referencia documental y no constituye asesoría legal ni certificación oficial de vigencia.
