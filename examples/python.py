import os

from crawlora_googlepatents import GooglePatentsClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with GooglePatentsClient(api_key=api_key) as client:
    search = client.search(q='wireless charging', num=3)
    print('search', search)
    detail = client.detail(number='US7657848B2')
    print('detail', detail)
