import { GooglePatentsClient } from "../src/index.js";

const client = new GooglePatentsClient({ apiKey: "test-key" });
void client.classification({"code": "sample"});
void client.request("googlepatents-classification", {"code": "sample"});
const streamResponse: Promise<Response> = client.request("googlepatents-classification", {"code": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("googlepatents-classification", {"code": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.classification({"code": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("googlepatents-classification", {"code": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("googlepatents-classification", {"code": "sample"}, { responseType: "text" });
void rawText;


void client.coverage();
void client.request("googlepatents-coverage");
// @ts-expect-error The selected operation requires its documented params.
void client.classification();
