# Crawlora Google Patents API client for Java

The official Java client for Crawlora's hosted Google Patents API. It exposes 6 endpoints covering patent search, detail records, classification, citations, and similar patents. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-googlepatents</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-java-console) to get an API key.

```java
import net.crawlora.googlepatents.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.search(Map.ofEntries(Map.entry("q", "wireless charging"), Map.entry("num", 3)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Google Patents API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-googlepatents/blob/main/docs/usage.md) also lists parameters and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/googlepatents/classification` | `googlepatents-classification` | Look up a Cooperative Patent Classification (CPC) symbol |
| `GET` | `/googlepatents/coverage` | `googlepatents-coverage` | Google Patents database coverage: grants and applications indexed per country per year |
| `GET` | `/googlepatents/detail` | `googlepatents-detail` | A single patent's bibliographic data, abstract, claims, description, citations, and family |
| `GET` | `/googlepatents/recent` | `googlepatents-recent` | Browse patent publications indexed by Google Patents for one ISO week |
| `GET` | `/googlepatents/search` | `googlepatents-search` | Search Google Patents by keyword, inventor, assignee, and other filters |
| `GET` | `/googlepatents/suggest` | `googlepatents-suggest` | Autocomplete an inventor or assignee name for Google Patents search |

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-googlepatents)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-java-api-docs)
