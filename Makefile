.PHONY: help install build serve audit audit-json test-audit aeo-check aeo-eval aeo-checklist clean

PORT ?= 4000

help: ## Show available development commands
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-14s\033[0m %s\n", $$1, $$2}'

install: ## Install Ruby dependencies locally into vendor/bundle
	bundle install --path vendor/bundle

build: ## Build production static site into _site/ (UTC to match GitHub Pages & CI)
	TZ=UTC bundle exec jekyll build --trace

serve: ## Start local development server (default PORT=4000)
	bundle exec jekyll serve --host 127.0.0.1 --port $(PORT)

audit: build ## Build site and run automated SEO, link, schema & GEO audit
	python3 scripts/audit_site.py

audit-json: build ## Build site and emit machine-readable JSON audit report
	python3 scripts/audit_site.py --json

test-audit: ## Run unit tests for scripts/audit_site.py
	python3 -m unittest discover -s scripts -p "test_*.py" -v

aeo-check: ## Validate scripts/aeo_prompts.yml, target routes in _site/, and API key config
	python3 scripts/run_aeo_eval.py --dry-run

aeo-eval: ## Run monthly AEO citation eval across configured search-grounded LLM APIs
	python3 scripts/run_aeo_eval.py

aeo-checklist: ## Generate monthly manual AEO scorecard Markdown sheet (gitignored)
	python3 scripts/run_aeo_eval.py --manual-checklist

clean: ## Remove generated _site/ and Jekyll caches
	rm -rf _site .sass-cache .jekyll-cache .jekyll-metadata
