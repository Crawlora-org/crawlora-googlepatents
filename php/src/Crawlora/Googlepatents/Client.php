<?php

declare(strict_types=1);

namespace Crawlora\Googlepatents;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'googlepatents';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 6;
    public const OPERATION_IDS = ["googlepatents-classification", "googlepatents-coverage", "googlepatents-detail", "googlepatents-recent", "googlepatents-search", "googlepatents-suggest"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"googlepatents-classification": {"bodyParam": null, "bodyRequired": false, "id": "googlepatents-classification", "method": "GET", "params": [{"description": "CPC classification symbol", "in": "query", "name": "code", "required": true, "type": "string", "x-example": "A61K31/00"}], "path": "/googlepatents/classification", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "code", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "googlepatents-coverage": {"bodyParam": null, "bodyRequired": false, "id": "googlepatents-coverage", "method": "GET", "params": [], "path": "/googlepatents/coverage", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "googlepatents-detail": {"bodyParam": null, "bodyRequired": false, "id": "googlepatents-detail", "method": "GET", "params": [{"description": "Publication number, e.g. US10758101B2", "in": "query", "name": "number", "required": true, "type": "string", "x-example": "US10758101B2"}, {"description": "Language code for the translated page, default en", "in": "query", "name": "lang", "type": "string", "x-example": "en"}], "path": "/googlepatents/detail", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "number", "required": true, "type": "string"}, {"in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}, "googlepatents-recent": {"bodyParam": null, "bodyRequired": false, "id": "googlepatents-recent", "method": "GET", "params": [{"description": "ISO 8601 week, format YYYY-Www", "in": "query", "name": "week", "required": true, "type": "string", "x-example": "2026-W20"}], "path": "/googlepatents/recent", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "week", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "googlepatents-search": {"bodyParam": null, "bodyRequired": false, "id": "googlepatents-search", "method": "GET", "params": [{"description": "Free-text search query", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "battery"}, {"description": "Filter by inventor name", "in": "query", "name": "inventor", "type": "string", "x-example": "Thomas Fogarty"}, {"description": "Filter by assignee/applicant name", "in": "query", "name": "assignee", "type": "string", "x-example": "Emerson Electric"}, {"description": "Filter by patent office/authority code, e.g. US, EP, WO, CN, JP", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"description": "Filter by legal status. Allowed values: GRANT, APPLICATION", "enum": ["GRANT", "APPLICATION"], "in": "query", "name": "status", "type": "string", "x-example": "GRANT"}, {"description": "Filter by document type. Allowed values: PATENT, DESIGN", "enum": ["PATENT", "DESIGN"], "in": "query", "name": "type", "type": "string", "x-example": "PATENT"}, {"description": "Filter by document language. Allowed values: ENGLISH, GERMAN, CHINESE, FRENCH, SPANISH, ARABIC, JAPANESE, KOREAN, PORTUGUESE, RUSSIAN, ITALIAN, DUTCH, SWEDISH, FINNISH, NORWEGIAN, DANISH", "enum": ["ENGLISH", "GERMAN", "CHINESE", "FRENCH", "SPANISH", "ARABIC", "JAPANESE", "KOREAN", "PORTUGUESE", "RUSSIAN", "ITALIAN", "DUTCH", "SWEDISH", "FINNISH", "NORWEGIAN", "DANISH"], "in": "query", "name": "language", "type": "string", "x-example": "ENGLISH"}, {"description": "Which date before/after filter. Allowed values: priority, filing, publication. Defaults to priority when before/after is set", "enum": ["priority", "filing", "publication"], "in": "query", "name": "date_field", "type": "string", "x-example": "priority"}, {"description": "Only results dated on or before this date (YYYY-MM-DD)", "in": "query", "name": "before", "type": "string", "x-example": "2021-12-31"}, {"description": "Only results dated on or after this date (YYYY-MM-DD)", "in": "query", "name": "after", "type": "string", "x-example": "2020-01-01"}, {"description": "Sort order. Allowed values: relevance, new, old. Defaults to relevance", "enum": ["relevance", "new", "old"], "in": "query", "name": "sort", "type": "string", "x-example": "relevance"}, {"description": "Results per page, default 10, max 100", "in": "query", "name": "num", "type": "integer", "x-example": 10}, {"description": "Page number, 0-indexed, default 0", "in": "query", "name": "page", "type": "integer", "x-example": 0}], "path": "/googlepatents/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "inventor", "type": "string"}, {"in": "query", "name": "assignee", "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"enum": ["GRANT", "APPLICATION"], "in": "query", "name": "status", "type": "string"}, {"enum": ["PATENT", "DESIGN"], "in": "query", "name": "type", "type": "string"}, {"enum": ["ENGLISH", "GERMAN", "CHINESE", "FRENCH", "SPANISH", "ARABIC", "JAPANESE", "KOREAN", "PORTUGUESE", "RUSSIAN", "ITALIAN", "DUTCH", "SWEDISH", "FINNISH", "NORWEGIAN", "DANISH"], "in": "query", "name": "language", "type": "string"}, {"enum": ["priority", "filing", "publication"], "in": "query", "name": "date_field", "type": "string"}, {"in": "query", "name": "before", "type": "string"}, {"in": "query", "name": "after", "type": "string"}, {"enum": ["relevance", "new", "old"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "num", "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "googlepatents-suggest": {"bodyParam": null, "bodyRequired": false, "id": "googlepatents-suggest", "method": "GET", "params": [{"description": "Which field to autocomplete. Allowed values: inventor, assignee", "enum": ["inventor", "assignee"], "in": "query", "name": "field", "required": true, "type": "string", "x-example": "inventor"}, {"description": "Partial name typed so far", "in": "query", "name": "value", "required": true, "type": "string", "x-example": "John"}], "path": "/googlepatents/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["inventor", "assignee"], "in": "query", "name": "field", "required": true, "type": "string"}, {"in": "query", "name": "value", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-googlepatents-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function classification(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("googlepatents-classification", $params, $responseType);
    }
    public function coverage(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("googlepatents-coverage", $params, $responseType);
    }
    public function detail(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("googlepatents-detail", $params, $responseType);
    }
    public function recent(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("googlepatents-recent", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("googlepatents-search", $params, $responseType);
    }
    public function suggest(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("googlepatents-suggest", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
