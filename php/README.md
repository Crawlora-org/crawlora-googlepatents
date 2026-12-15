# Crawlora Google Patents API client for PHP (`crawlora/googlepatents`)

This PHP package calls Crawlora's hosted Google Patents API at `https://api.crawlora.net/api/v1`. It exposes 6 endpoints covering patent search, detail records, classification, citations, and similar patents. It does not call or scrape Google Patents directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-php-pricing)

## Install

```sh
composer require crawlora/googlepatents
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Googlepatents\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("googlepatents-search", ['q' => 'wireless charging', 'num' => 3]);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 6 API operations.

## Supported Google Patents API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-googlepatents/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/googlepatents/classification` | `googlepatents-classification` | Look up a Cooperative Patent Classification (CPC) symbol |
| `GET` | `/googlepatents/coverage` | `googlepatents-coverage` | Google Patents database coverage: grants and applications indexed per country per year |
| `GET` | `/googlepatents/detail` | `googlepatents-detail` | A single patent's bibliographic data, abstract, claims, description, citations, and family |
| `GET` | `/googlepatents/recent` | `googlepatents-recent` | Browse patent publications indexed by Google Patents for one ISO week |
| `GET` | `/googlepatents/search` | `googlepatents-search` | Search Google Patents by keyword, inventor, assignee, and other filters |
| `GET` | `/googlepatents/suggest` | `googlepatents-suggest` | Autocomplete an inventor or assignee name for Google Patents search |

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-googlepatents). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-googlepatents/blob/main/docs/usage.md).
