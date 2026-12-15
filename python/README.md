# crawlora-googlepatents — Google Patents API client for Python

Python client for Crawlora's hosted Google Patents API. It exposes 6 API endpoints covering patent search, detail records, classification, citations, and similar patents. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-python-homepage); the package does not run a browser or scrape
Google Patents locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Google Patents or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-python-pricing)

## Install

```sh
python -m pip install crawlora-googlepatents
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_googlepatents import GooglePatentsClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with GooglePatentsClient(api_key=api_key) as client:
    result_1 = client.search(q='wireless charging', num=3)
    print(result_1)
    result_2 = client.detail(number='US7657848B2')
    print(result_2)
```

The package also exports `Client` as an alias for `GooglePatentsClient`. Operation
methods are available directly in snake_case and through the `googlepatents`
group. The async package client is `AsyncGooglePatentsClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-googlepatents/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-googlepatents/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_googlepatents import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(q='wireless charging', num=3)
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-googlepatents/blob/main/examples/python.py) for a complete usage example.

## Supported Google Patents API endpoints

This package exposes every route below through direct snake_case methods and the `googlepatents` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-googlepatents/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/googlepatents/classification` | `googlepatents-classification` | Look up a Cooperative Patent Classification (CPC) symbol |
| `GET` | `/googlepatents/coverage` | `googlepatents-coverage` | Google Patents database coverage: grants and applications indexed per country per year |
| `GET` | `/googlepatents/detail` | `googlepatents-detail` | A single patent's bibliographic data, abstract, claims, description, citations, and family |
| `GET` | `/googlepatents/recent` | `googlepatents-recent` | Browse patent publications indexed by Google Patents for one ISO week |
| `GET` | `/googlepatents/search` | `googlepatents-search` | Search Google Patents by keyword, inventor, assignee, and other filters |
| `GET` | `/googlepatents/suggest` | `googlepatents-suggest` | Autocomplete an inventor or assignee name for Google Patents search |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
