require "json"
require "net/http"
require "uri"

module Crawlora
  module Googlepatents
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"googlepatents-classification": {"bodyParam": null, "bodyRequired": false, "id": "googlepatents-classification", "method": "GET", "params": [{"description": "CPC classification symbol", "in": "query", "name": "code", "required": true, "type": "string", "x-example": "A61K31/00"}], "path": "/googlepatents/classification", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "code", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "googlepatents-coverage": {"bodyParam": null, "bodyRequired": false, "id": "googlepatents-coverage", "method": "GET", "params": [], "path": "/googlepatents/coverage", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "googlepatents-detail": {"bodyParam": null, "bodyRequired": false, "id": "googlepatents-detail", "method": "GET", "params": [{"description": "Publication number, e.g. US10758101B2", "in": "query", "name": "number", "required": true, "type": "string", "x-example": "US10758101B2"}, {"description": "Language code for the translated page, default en", "in": "query", "name": "lang", "type": "string", "x-example": "en"}], "path": "/googlepatents/detail", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "number", "required": true, "type": "string"}, {"in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}, "googlepatents-recent": {"bodyParam": null, "bodyRequired": false, "id": "googlepatents-recent", "method": "GET", "params": [{"description": "ISO 8601 week, format YYYY-Www", "in": "query", "name": "week", "required": true, "type": "string", "x-example": "2026-W20"}], "path": "/googlepatents/recent", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "week", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "googlepatents-search": {"bodyParam": null, "bodyRequired": false, "id": "googlepatents-search", "method": "GET", "params": [{"description": "Free-text search query", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "battery"}, {"description": "Filter by inventor name", "in": "query", "name": "inventor", "type": "string", "x-example": "Thomas Fogarty"}, {"description": "Filter by assignee/applicant name", "in": "query", "name": "assignee", "type": "string", "x-example": "Emerson Electric"}, {"description": "Filter by patent office/authority code, e.g. US, EP, WO, CN, JP", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"description": "Filter by legal status. Allowed values: GRANT, APPLICATION", "enum": ["GRANT", "APPLICATION"], "in": "query", "name": "status", "type": "string", "x-example": "GRANT"}, {"description": "Filter by document type. Allowed values: PATENT, DESIGN", "enum": ["PATENT", "DESIGN"], "in": "query", "name": "type", "type": "string", "x-example": "PATENT"}, {"description": "Filter by document language. Allowed values: ENGLISH, GERMAN, CHINESE, FRENCH, SPANISH, ARABIC, JAPANESE, KOREAN, PORTUGUESE, RUSSIAN, ITALIAN, DUTCH, SWEDISH, FINNISH, NORWEGIAN, DANISH", "enum": ["ENGLISH", "GERMAN", "CHINESE", "FRENCH", "SPANISH", "ARABIC", "JAPANESE", "KOREAN", "PORTUGUESE", "RUSSIAN", "ITALIAN", "DUTCH", "SWEDISH", "FINNISH", "NORWEGIAN", "DANISH"], "in": "query", "name": "language", "type": "string", "x-example": "ENGLISH"}, {"description": "Which date before/after filter. Allowed values: priority, filing, publication. Defaults to priority when before/after is set", "enum": ["priority", "filing", "publication"], "in": "query", "name": "date_field", "type": "string", "x-example": "priority"}, {"description": "Only results dated on or before this date (YYYY-MM-DD)", "in": "query", "name": "before", "type": "string", "x-example": "2021-12-31"}, {"description": "Only results dated on or after this date (YYYY-MM-DD)", "in": "query", "name": "after", "type": "string", "x-example": "2020-01-01"}, {"description": "Sort order. Allowed values: relevance, new, old. Defaults to relevance", "enum": ["relevance", "new", "old"], "in": "query", "name": "sort", "type": "string", "x-example": "relevance"}, {"description": "Results per page, default 10, max 100", "in": "query", "name": "num", "type": "integer", "x-example": 10}, {"description": "Page number, 0-indexed, default 0", "in": "query", "name": "page", "type": "integer", "x-example": 0}], "path": "/googlepatents/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "inventor", "type": "string"}, {"in": "query", "name": "assignee", "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"enum": ["GRANT", "APPLICATION"], "in": "query", "name": "status", "type": "string"}, {"enum": ["PATENT", "DESIGN"], "in": "query", "name": "type", "type": "string"}, {"enum": ["ENGLISH", "GERMAN", "CHINESE", "FRENCH", "SPANISH", "ARABIC", "JAPANESE", "KOREAN", "PORTUGUESE", "RUSSIAN", "ITALIAN", "DUTCH", "SWEDISH", "FINNISH", "NORWEGIAN", "DANISH"], "in": "query", "name": "language", "type": "string"}, {"enum": ["priority", "filing", "publication"], "in": "query", "name": "date_field", "type": "string"}, {"in": "query", "name": "before", "type": "string"}, {"in": "query", "name": "after", "type": "string"}, {"enum": ["relevance", "new", "old"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "num", "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "googlepatents-suggest": {"bodyParam": null, "bodyRequired": false, "id": "googlepatents-suggest", "method": "GET", "params": [{"description": "Which field to autocomplete. Allowed values: inventor, assignee", "enum": ["inventor", "assignee"], "in": "query", "name": "field", "required": true, "type": "string", "x-example": "inventor"}, {"description": "Partial name typed so far", "in": "query", "name": "value", "required": true, "type": "string", "x-example": "John"}], "path": "/googlepatents/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["inventor", "assignee"], "in": "query", "name": "field", "required": true, "type": "string"}, {"in": "query", "name": "value", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["googlepatents-classification", "googlepatents-coverage", "googlepatents-detail", "googlepatents-recent", "googlepatents-search", "googlepatents-suggest"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-googlepatents-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('classification') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('googlepatents-classification', params, response_type: response_type)
      end
      define_method('coverage') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('googlepatents-coverage', params, response_type: response_type)
      end
      define_method('detail') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('googlepatents-detail', params, response_type: response_type)
      end
      define_method('recent') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('googlepatents-recent', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('googlepatents-search', params, response_type: response_type)
      end
      define_method('suggest') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('googlepatents-suggest', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
