import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class GooglePatentsClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-googlepatents-js/0.1.0" });
    this["classification"] = (...args) => this.request("googlepatents-classification", ...args);
    this["coverage"] = (...args) => this.request("googlepatents-coverage", ...args);
    this["detail"] = (...args) => this.request("googlepatents-detail", ...args);
    this["recent"] = (...args) => this.request("googlepatents-recent", ...args);
    this["search"] = (...args) => this.request("googlepatents-search", ...args);
    this["suggest"] = (...args) => this.request("googlepatents-suggest", ...args);
  }
}

export { GooglePatentsClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default GooglePatentsClient;
