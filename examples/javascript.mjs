import { GooglePatentsClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new GooglePatentsClient({ apiKey });

  const search = await client.search({ q: "wireless charging", num: 3 });
  console.log("search", search);
  const detail = await client.detail({ number: "US7657848B2" });
  console.log("detail", detail);
