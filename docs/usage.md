# Google Patents API endpoint reference and client usage

This reference lists all 6 public Google Patents API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/googlepatents`, `crawlora-googlepatents`, and `crawlora-googlepatents` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Google Patents locally; Crawlora is independent from and not endorsed by Google Patents or its owners.

The package tracks the public API contract revision `sha256:990b2a1f0c7e633ab3f69d67ea1f25d99d31199150de00119632eb5e4474ea8e` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `googlepatents`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `classification` | `classification` | `googlepatents.classification` | `GET /googlepatents/classification` | `code` (query, required) | Look up a Cooperative Patent Classification (CPC) symbol |
| `coverage` | `coverage` | `googlepatents.coverage` | `GET /googlepatents/coverage` | — | Google Patents database coverage: grants and applications indexed per country per year |
| `detail` | `detail` | `googlepatents.detail` | `GET /googlepatents/detail` | `number` (query, required), `lang` (query, optional) | A single patent's bibliographic data, abstract, claims, description, citations, and family |
| `recent` | `recent` | `googlepatents.recent` | `GET /googlepatents/recent` | `week` (query, required) | Browse patent publications indexed by Google Patents for one ISO week |
| `search` | `search` | `googlepatents.search` | `GET /googlepatents/search` | `q` (query, required), `inventor` (query, optional), `assignee` (query, optional), `country` (query, optional), `status` (query, optional; values: `GRANT`, `APPLICATION`), `type` (query, optional; values: `PATENT`, `DESIGN`), `language` (query, optional; values: `ENGLISH`, `GERMAN`, `CHINESE`, `FRENCH`, `SPANISH`, `ARABIC`, `JAPANESE`, `KOREAN`, `PORTUGUESE`, `RUSSIAN`, `ITALIAN`, `DUTCH`, `SWEDISH`, `FINNISH`, `NORWEGIAN`, `DANISH`), `date_field` (query, optional; values: `priority`, `filing`, `publication`), `before` (query, optional), `after` (query, optional), `sort` (query, optional; values: `relevance`, `new`, `old`), `num` (query, optional), `page` (query, optional) | Search Google Patents by keyword, inventor, assignee, and other filters |
| `suggest` | `suggest` | `googlepatents.suggest` | `GET /googlepatents/suggest` | `field` (query, required; values: `inventor`, `assignee`), `value` (query, required) | Autocomplete an inventor or assignee name for Google Patents search |

## Client forms

- JavaScript: import `GooglePatentsClient` (also exported as `Client`) from `@crawlora-org/googlepatents`; use `new GooglePatentsClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `GooglePatentsClient` (also exported as `Client`) from `crawlora_googlepatents`; use `with GooglePatentsClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncGooglePatentsClient`, used with `async with` and `await`.
- Rust: add `crawlora-googlepatents` with Cargo; import `Client` and the generated operation parameter struct, then call `client.googlepatents.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-googlepatents/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
