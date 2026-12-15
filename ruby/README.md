# Crawlora Google Patents API client for Ruby (`crawlora-googlepatents`)

This Ruby gem calls Crawlora's hosted Google Patents API at `https://api.crawlora.net/api/v1`. It exposes 6 endpoints covering patent search, detail records, classification, citations, and similar patents; it does not call or scrape Google Patents directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-ruby-pricing)

## Install

```ruby
gem "crawlora-googlepatents"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/googlepatents"

client = Crawlora::Googlepatents::Client.new
result = client.request("googlepatents-search", JSON.parse("{\"q\": \"wireless charging\", \"num\": 3}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 6 API operations.

```ruby
client = Crawlora::Googlepatents::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Google Patents API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-googlepatents/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/googlepatents/classification` | `googlepatents-classification` | Look up a Cooperative Patent Classification (CPC) symbol |
| `GET` | `/googlepatents/coverage` | `googlepatents-coverage` | Google Patents database coverage: grants and applications indexed per country per year |
| `GET` | `/googlepatents/detail` | `googlepatents-detail` | A single patent's bibliographic data, abstract, claims, description, citations, and family |
| `GET` | `/googlepatents/recent` | `googlepatents-recent` | Browse patent publications indexed by Google Patents for one ISO week |
| `GET` | `/googlepatents/search` | `googlepatents-search` | Search Google Patents by keyword, inventor, assignee, and other filters |
| `GET` | `/googlepatents/suggest` | `googlepatents-suggest` | Autocomplete an inventor or assignee name for Google Patents search |

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-googlepatents) for account setup, the API operation reference, and release history.
