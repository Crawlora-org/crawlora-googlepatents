# Crawlora Google Patents Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `6`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| googlepatents | `googlepatents.classification` | `googlepatents-classification` | `GET /googlepatents/classification` | `code` (query String required) | `ApiKeyAuth` | `GooglepatentsClassificationResponse` |  |
| googlepatents | `googlepatents.coverage` | `googlepatents-coverage` | `GET /googlepatents/coverage` | none | `ApiKeyAuth` | `GooglepatentsCoverageResponse` |  |
| googlepatents | `googlepatents.detail` | `googlepatents-detail` | `GET /googlepatents/detail` | `number` (query String required)<br>`lang` (query String) | `ApiKeyAuth` | `GooglepatentsDetailResponse` |  |
| googlepatents | `googlepatents.recent` | `googlepatents-recent` | `GET /googlepatents/recent` | `week` (query String required) | `ApiKeyAuth` | `GooglepatentsRecentResponse` |  |
| googlepatents | `googlepatents.search` | `googlepatents-search` | `GET /googlepatents/search` | `q` (query String required)<br>`inventor` (query String)<br>`assignee` (query String)<br>`country` (query String)<br>`status` (query String enum{GRANT, APPLICATION})<br>`type` (query String enum{PATENT, DESIGN})<br>`language` (query String enum{ENGLISH, GERMAN, CHINESE, FRENCH, SPANISH, ARABIC, JAPANESE, KOREAN, PORTUGUESE, RUSSIAN, ITALIAN, DUTCH, SWEDISH, FINNISH, NORWEGIAN, DANISH})<br>`date_field` (query String enum{priority, filing, publication})<br>`before` (query String)<br>`after` (query String)<br>`sort` (query String enum{relevance, new, old})<br>`num` (query i64)<br>`page` (query i64) | `ApiKeyAuth` | `GooglepatentsSearchResponse` |  |
| googlepatents | `googlepatents.suggest` | `googlepatents-suggest` | `GET /googlepatents/suggest` | `field` (query String enum{inventor, assignee} required)<br>`value` (query String required) | `ApiKeyAuth` | `GooglepatentsSuggestResponse` |  |
