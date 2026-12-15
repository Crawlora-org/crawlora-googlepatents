# Crawlora Google Patents JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `6`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| googlepatents | `googlepatents.classification` | `googlepatents-classification` | `GET /googlepatents/classification` | `code` (query string required) | `ApiKeyAuth` | `GooglepatentsClassificationResponse` |  |
| googlepatents | `googlepatents.coverage` | `googlepatents-coverage` | `GET /googlepatents/coverage` | none | `ApiKeyAuth` | `GooglepatentsCoverageResponse` |  |
| googlepatents | `googlepatents.detail` | `googlepatents-detail` | `GET /googlepatents/detail` | `number` (query string required)<br>`lang` (query string) | `ApiKeyAuth` | `GooglepatentsDetailResponse` |  |
| googlepatents | `googlepatents.recent` | `googlepatents-recent` | `GET /googlepatents/recent` | `week` (query string required) | `ApiKeyAuth` | `GooglepatentsRecentResponse` |  |
| googlepatents | `googlepatents.search` | `googlepatents-search` | `GET /googlepatents/search` | `q` (query string required)<br>`inventor` (query string)<br>`assignee` (query string)<br>`country` (query string)<br>`status` (query "GRANT" \| "APPLICATION")<br>`type` (query "PATENT" \| "DESIGN")<br>`language` (query "ENGLISH" \| "GERMAN" \| "CHINESE" \| "FRENCH" \| "SPANISH" \| "ARABIC" \| "JAPANESE" \| "KOREAN" \| "PORTUGUESE" \| "RUSSIAN" \| "ITALIAN" \| "DUTCH" \| "SWEDISH" \| "FINNISH" \| "NORWEGIAN" \| "DANISH")<br>`date_field` (query "priority" \| "filing" \| "publication")<br>`before` (query string)<br>`after` (query string)<br>`sort` (query "relevance" \| "new" \| "old")<br>`num` (query number)<br>`page` (query number) | `ApiKeyAuth` | `GooglepatentsSearchResponse` |  |
| googlepatents | `googlepatents.suggest` | `googlepatents-suggest` | `GET /googlepatents/suggest` | `field` (query "inventor" \| "assignee" required)<br>`value` (query string required) | `ApiKeyAuth` | `GooglepatentsSuggestResponse` |  |
