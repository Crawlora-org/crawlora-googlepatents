require_relative "lib/crawlora/googlepatents/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-googlepatents"
  spec.version = Crawlora::Googlepatents::VERSION
  spec.summary = "Google Patents API client for Crawlora (6 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Google Patents API. Access patent search, detail records, classification, citations, and similar patents. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=googlepatents-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-googlepatents", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-googlepatents/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
