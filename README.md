# Google Patents clients for Crawlora

Official Crawlora client packages for the hosted Google Patents API. Access 6 API endpoints covering patent search, detail records, classification, citations, and similar patents from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Google Patents locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Google Patents or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/googlepatents`](javascript/README.md)
- Python: [`crawlora-googlepatents`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-googlepatents`](go.mod)
- Ruby: [`crawlora-googlepatents`](ruby/README.md)
- Java: [`net.crawlora:crawlora-googlepatents:0.1.0`](java/README.md)
- PHP: [`crawlora/googlepatents`](php/README.md)
- Rust: [`crawlora-googlepatents`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 6 selected public Google Patents API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/googlepatents/classification` | `googlepatents-classification` | Look up a Cooperative Patent Classification (CPC) symbol |
| `GET` | `/googlepatents/coverage` | `googlepatents-coverage` | Google Patents database coverage: grants and applications indexed per country per year |
| `GET` | `/googlepatents/detail` | `googlepatents-detail` | A single patent's bibliographic data, abstract, claims, description, citations, and family |
| `GET` | `/googlepatents/recent` | `googlepatents-recent` | Browse patent publications indexed by Google Patents for one ISO week |
| `GET` | `/googlepatents/search` | `googlepatents-search` | Search Google Patents by keyword, inventor, assignee, and other filters |
| `GET` | `/googlepatents/suggest` | `googlepatents-suggest` | Autocomplete an inventor or assignee name for Google Patents search |

## License

MIT. See [LICENSE](LICENSE).
