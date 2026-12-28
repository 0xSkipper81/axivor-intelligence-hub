# Use Axivor through the Nevermined Catalog

[Catalog entry](https://nevermined.app/catalog/axivor-intelligence-research-data-quality) · [Access guide](https://axivor.eu/access/) · [Developer Hub](README.md) · [Tagged OpenAPI](https://nvm---ax-x201-vgd7cd74bq-ew.a.run.app/openapi.json) · [x402 offers](https://nvm---ax-x201-vgd7cd74bq-ew.a.run.app/.well-known/x402.json)

Choose a row below for its complete JSON request schema, response schema, examples and fixed seller price. Each file describes a single POST operation. The examples are synthetic fixtures. For the direct path use the **tagged origin** plus the exact path in the table. Send only authorized nonconfidential evidence. Never include API keys, wallet secrets or sensitive records in evidence.

## Try claim verification without spending

Install Python 3, or use your existing Python 3 interpreter. From a checkout of this Hub, inspect the fixture and request an unsigned challenge. No merchant key, account or wallet is needed for either step. This program never signs, follows redirects or retries. It does not execute the analysis.

```sh
python3 nevermined/quote.py
```

The example asks whether Atlas charges USD 12 per month in the EU. One supplied record says 12, another says 19. The expected successful JSON includes this summary. The full response is under responses → 200 → content → application/json → example in the matching contract.

```json
{"summary":"Verify claim — partial. 2 eligible records, 1 conflicts. mixed."}
```

A mixed result means the supplied evidence conflicts. It does not establish a correct current price. The 402 proves the offer only. There is no claim of a completed Nevermined Router settlement here.

## Optional paid execution

1. Select either the direct tagged URL or Nevermined Router. Do not send the same order down both paths. Router access may have its own credentials, terms and fee. Check its current checkout total before proceeding. No Axivor subscription is required.
2. For direct execution use a compatible x402 v2 exact client and a buyer wallet funded with native USDC on Base Mainnet (eip155:8453). Verify the network, asset, resource URL, recipient, expiry, method and amount in the live PAYMENT-REQUIRED header. The example costs 50,000 atomic units, 0.050 USDC. No merchant API key, token approval or direct transfer is needed. Use a wallet that supports typed transfer authorizations.
3. Review the exact body in requestBody → content → application/json → example. Validate inputs before signing. Require explicit buyer approval for one amount and one operation. Sign once via the wallet. POST that JSON with Content-Type application/json and the x402 PAYMENT-SIGNATURE header. Do not manually transfer USDC or reuse an authorization.
4. On HTTP 200 verify PAYMENT-RESPONSE, successful receipt, amount and JSON result. Record the transaction identifier privately. Payment may settle even if delivery is interrupted. Never retry a signed call automatically. There is no public idempotency guarantee. If a timeout or ambiguous result occurs, check the wallet and receipt first. Contact support before a new purchase.

## Operational limits and errors

Synchronous HTTP only. No polling, progress or webhook. The tagged service has two concurrent request slots per instance and a one-instance maximum. There is no guaranteed per-buyer rate. Shared capacity and admission limits apply. Keep JSON under 1 MiB and obey the narrower schema limits. Allow time for cold start and signature processing. The private analytical call has a 38-second timeout and the gateway has a 60-second request ceiling. These are limits, not response guarantees.

A typical gateway error body is `{"error":"Request unavailable"}`. Inspect the HTTP status first. A 402 may have an empty body. Read its payment header. For 400 or 415 check JSON, schema, content type and signatures. For 404 or 405 verify the path, method and absence of query parameters. For 429 or 5xx wait before another unsigned quote. With any signed request reconcile payment first. Never send signatures, customer evidence or credentials to support. Provide UTC time, operation, status and a public transaction hash if necessary. Contact [Axivor support](mailto:support@axivor.eu).

## Operation index

Prices are seller quotes in Base USDC. Router fees, where applicable, are separate. Examples are offline references and should be checked against the live offer.

### Research Intelligence

| POST path and contract | Outcome | USDC |
|---|---|---:|
| [`/v1/research-intelligence/align_claim_evidence`](nevermined/align_claim_evidence.json) | Match claims to source passages | 0.010 |
| [`/v1/research-intelligence/assess_evidence_freshness`](nevermined/assess_evidence_freshness.json) | Check whether citations are out of date | 0.010 |
| [`/v1/research-intelligence/audit_information_consistency`](nevermined/audit_information_consistency.json) | Audit conflicting claims across sources | 0.030 |
| [`/v1/research-intelligence/capture_offer_terms`](nevermined/capture_offer_terms.json) | Extract pricing and contract terms from offer records | 0.012 |
| [`/v1/research-intelligence/compare_document_versions`](nevermined/compare_document_versions.json) | Compare document revisions for material changes | 0.012 |
| [`/v1/research-intelligence/compare_products`](nevermined/compare_products.json) | Compare products by cost for a usage scenario | 0.090 |
| [`/v1/research-intelligence/detect_claim_conflicts`](nevermined/detect_claim_conflicts.json) | Find contradictions in reported facts | 0.010 |
| [`/v1/research-intelligence/discover_recent_updates`](nevermined/discover_recent_updates.json) | Find recent changes in dated sources | 0.010 |
| [`/v1/research-intelligence/extract_page_records`](nevermined/extract_page_records.json) | Extract structured JSON records from HTML | 0.012 |
| [`/v1/research-intelligence/extract_source_tables`](nevermined/extract_source_tables.json) | Extract structured tables from HTML | 0.012 |
| [`/v1/research-intelligence/find_official_series`](nevermined/find_official_series.json) | Find the World Bank population indicator | 0.005 |
| [`/v1/research-intelligence/find_primary_sources`](nevermined/find_primary_sources.json) | Identify primary sources in a candidate list | 0.010 |
| [`/v1/research-intelligence/find_publications`](nevermined/find_publications.json) | Crossref publication search by title and date | 0.005 |
| [`/v1/research-intelligence/get_publication_record`](nevermined/get_publication_record.json) | Look up a DOI and its citation metadata | 0.005 |
| [`/v1/research-intelligence/investigate_source_changes`](nevermined/investigate_source_changes.json) | Find claims affected by a source revision | 0.030 |
| [`/v1/research-intelligence/locate_document_evidence`](nevermined/locate_document_evidence.json) | Find matching document passages and page references | 0.012 |
| [`/v1/research-intelligence/lookup_organization`](nevermined/lookup_organization.json) | Match company identifiers to supplied registry records | 0.005 |
| [`/v1/research-intelligence/measure_evidence_coverage`](nevermined/measure_evidence_coverage.json) | Measure citation coverage and identify unsupported claims | 0.010 |
| [`/v1/research-intelligence/normalize_offer_costs`](nevermined/normalize_offer_costs.json) | Estimate comparable costs from pricing tiers | 0.010 |
| [`/v1/research-intelligence/prepare_evidence_brief`](nevermined/prepare_evidence_brief.json) | Prepare an evidence brief with sources and open questions | 0.030 |
| [`/v1/research-intelligence/read_indicator_series`](nevermined/read_indicator_series.json) | Get annual World Bank population data by country | 0.005 |
| [`/v1/research-intelligence/read_public_document`](nevermined/read_public_document.json) | Extract PDF text from supplied documents | 0.012 |
| [`/v1/research-intelligence/reconcile_official_indicators`](nevermined/reconcile_official_indicators.json) | World Bank population trends across countries | 0.030 |
| [`/v1/research-intelligence/research_company`](nevermined/research_company.json) | Check company claims against supplied disclosures | 0.050 |
| [`/v1/research-intelligence/research_topic`](nevermined/research_topic.json) | Research a topic with citations and evidence gaps | 0.090 |
| [`/v1/research-intelligence/retrieve_page`](nevermined/retrieve_page.json) | Extract readable text from static HTML | 0.005 |
| [`/v1/research-intelligence/review_market_landscape`](nevermined/review_market_landscape.json) | Build a market shortlist from supplied evidence | 0.090 |
| [`/v1/research-intelligence/search_domains`](nevermined/search_domains.json) | Filter supplied search results by domain | 0.010 |
| [`/v1/research-intelligence/search_web`](nevermined/search_web.json) | Rank supplied web search results by relevance | 0.010 |
| [`/v1/research-intelligence/trace_source_lineage`](nevermined/trace_source_lineage.json) | Find duplicate reporting and independent sources | 0.010 |
| [`/v1/research-intelligence/verify_claim`](nevermined/verify_claim.json) | Verify claims against dated sources | 0.050 |

### Data Intelligence

| POST path and contract | Outcome | USDC |
|---|---|---:|
| [`/v1/data-intelligence/audit_data_quality`](nevermined/data_audit_data_quality.json) | Data quality checks for missing or inconsistent records | 0.05 |
| [`/v1/data-intelligence/audit_import_readiness`](nevermined/data_audit_import_readiness.json) | CSV validation before a supplier import | 0.05 |
| [`/v1/data-intelligence/audit_migration`](nevermined/data_audit_migration.json) | Data migration checks for source and target records | 0.05 |
| [`/v1/data-intelligence/balance_control_totals`](nevermined/data_balance_control_totals.json) | Financial control totals before posting | 0.05 |
| [`/v1/data-intelligence/check_field_mapping`](nevermined/data_check_field_mapping.json) | Source to target field mapping gaps | 0.05 |
| [`/v1/data-intelligence/check_field_rules`](nevermined/data_check_field_rules.json) | Column constraints and invalid records | 0.05 |
| [`/v1/data-intelligence/check_headers`](nevermined/data_check_headers.json) | Detect duplicate headers in CSV imports | 0.05 |
| [`/v1/data-intelligence/check_key_integrity`](nevermined/data_check_key_integrity.json) | Missing and duplicate primary keys | 0.05 |
| [`/v1/data-intelligence/check_references`](nevermined/data_check_references.json) | Orphan records and foreign key checks | 0.05 |
| [`/v1/data-intelligence/compare_distributions`](nevermined/data_compare_distributions.json) | Distribution drift between datasets | 0.05 |
| [`/v1/data-intelligence/compare_key_sets`](nevermined/data_compare_key_sets.json) | Missing and shared keys across tables | 0.05 |
| [`/v1/data-intelligence/compare_record_contracts`](nevermined/data_compare_record_contracts.json) | Record schema compatibility before migration | 0.05 |
| [`/v1/data-intelligence/compare_record_values`](nevermined/data_compare_record_values.json) | Field changes in matched records | 0.05 |
| [`/v1/data-intelligence/convert_table`](nevermined/data_convert_table.json) | Tabular data format conversion | 0.008 |
| [`/v1/data-intelligence/diff_structured_values`](nevermined/data_diff_structured_values.json) | Nested JSON differences by field | 0.006 |
| [`/v1/data-intelligence/inspect_delimited_text`](nevermined/data_inspect_delimited_text.json) | CSV parsing and malformed rows | 0.005 |
| [`/v1/data-intelligence/measure_completeness`](nevermined/data_measure_completeness.json) | Missing data by column | 0.05 |
| [`/v1/data-intelligence/preview_cleaning_plan`](nevermined/data_preview_cleaning_plan.json) | Data cleaning preview with before and after checks | 0.05 |
| [`/v1/data-intelligence/preview_deduplication`](nevermined/data_preview_deduplication.json) | Duplicate detection and record removal preview | 0.05 |
| [`/v1/data-intelligence/preview_table_merge`](nevermined/data_preview_table_merge.json) | Join cardinality and merge conflicts | 0.05 |
| [`/v1/data-intelligence/profile_columns`](nevermined/data_profile_columns.json) | Column profiling for missing and distinct values | 0.010 |
| [`/v1/data-intelligence/reconcile_datasets`](nevermined/data_reconcile_datasets.json) | Reconcile datasets by key and grouped totals | 0.05 |
| [`/v1/data-intelligence/review_quality_change`](nevermined/data_review_quality_change.json) | Data quality regression between snapshots | 0.05 |
| [`/v1/data-intelligence/validate_json_contract`](nevermined/data_validate_json_contract.json) | JSON contract compliance | 0.010 |

### API Intelligence

| POST path and contract | Outcome | USDC |
|---|---|---:|
| [`/v1/api-intelligence/assess_integration_readiness`](nevermined/api_assess_integration_readiness.json) | API integration readiness and blocking issues | 0.05 |
| [`/v1/api-intelligence/audit_api_migration`](nevermined/api_audit_api_migration.json) | API migration impact on existing clients | 0.05 |
| [`/v1/api-intelligence/audit_api_release`](nevermined/api_audit_api_release.json) | OpenAPI compatibility review before release | 0.05 |
| [`/v1/api-intelligence/audit_mcp_bridge`](nevermined/api_audit_mcp_bridge.json) | MCP validation for API tool mappings | 0.05 |
| [`/v1/api-intelligence/check_consumer_dependencies`](nevermined/api_check_consumer_dependencies.json) | Downstream consumer impact of API changes | 0.05 |
| [`/v1/api-intelligence/compare_access_requirements`](nevermined/api_compare_access_requirements.json) | API authentication requirement changes | 0.05 |
| [`/v1/api-intelligence/compare_api_surface`](nevermined/api_compare_api_surface.json) | Find breaking changes between OpenAPI versions | 0.020 |
| [`/v1/api-intelligence/compare_exchange_results`](nevermined/api_compare_exchange_results.json) | Response regression against expected behavior | 0.05 |
| [`/v1/api-intelligence/compare_mcp_catalogs`](nevermined/api_compare_mcp_catalogs.json) | MCP tool changes between versions | 0.05 |
| [`/v1/api-intelligence/compare_schema_acceptance`](nevermined/api_compare_schema_acceptance.json) | Schema compatibility and acceptance changes | 0.05 |
| [`/v1/api-intelligence/inspect_mcp_catalog`](nevermined/api_inspect_mcp_catalog.json) | MCP tool catalog inspection | 0.05 |
| [`/v1/api-intelligence/review_api_regression`](nevermined/api_review_api_regression.json) | Integration regression testing for API changes | 0.05 |
| [`/v1/api-intelligence/validate_api_request`](nevermined/api_validate_api_request.json) | API request validation against OpenAPI | 0.05 |
| [`/v1/api-intelligence/validate_api_response`](nevermined/api_validate_api_response.json) | API response validation against OpenAPI | 0.05 |
| [`/v1/api-intelligence/validate_mcp_exchange`](nevermined/api_validate_mcp_exchange.json) | MCP contract validation for requests and results | 0.05 |

### Web Intelligence

| POST path and contract | Outcome | USDC |
|---|---|---:|
| [`/v1/web-intelligence/ai_discoverability_audit`](nevermined/web_ai_discoverability_audit.json) | AI crawler access and search visibility audit | 0.05 |
| [`/v1/web-intelligence/analyze_http_delivery`](nevermined/web_analyze_http_delivery.json) | HTTP response latency and caching signals | 0.05 |
| [`/v1/web-intelligence/analyze_internal_links`](nevermined/web_analyze_internal_links.json) | Internal linking and navigation gaps | 0.05 |
| [`/v1/web-intelligence/audit_seo`](nevermined/web_audit_seo.json) | SEO audit of page titles, headings and canonicals | 0.05 |
| [`/v1/web-intelligence/audit_sitemap`](nevermined/web_audit_sitemap.json) | XML sitemap integrity | 0.05 |
| [`/v1/web-intelligence/check_accessibility`](nevermined/web_check_accessibility.json) | Page accessibility checks | 0.05 |
| [`/v1/web-intelligence/check_ai_crawler_access`](nevermined/web_check_ai_crawler_access.json) | AI bot access under robots rules | 0.05 |
| [`/v1/web-intelligence/check_broken_links`](nevermined/web_check_broken_links.json) | Broken internal links and redirect loops | 0.05 |
| [`/v1/web-intelligence/check_indexability`](nevermined/web_check_indexability.json) | Search indexing barriers | 0.05 |
| [`/v1/web-intelligence/compare_sites`](nevermined/web_compare_sites.json) | Website comparison from supplied snapshots | 0.05 |
| [`/v1/web-intelligence/detect_content_changes`](nevermined/web_detect_content_changes.json) | Changes between page versions | 0.05 |
| [`/v1/web-intelligence/detect_duplicate_content`](nevermined/web_detect_duplicate_content.json) | Duplicate pages and overlapping content | 0.05 |
| [`/v1/web-intelligence/ecommerce_quality_audit`](nevermined/web_ecommerce_quality_audit.json) | Ecommerce website audit before launch | 0.05 |
| [`/v1/web-intelligence/extract_structured_data`](nevermined/web_extract_structured_data.json) | Structured markup extraction | 0.006 |
| [`/v1/web-intelligence/html_to_markdown`](nevermined/web_html_to_markdown.json) | Convert HTML to Markdown with safe links | 0.006 |
| [`/v1/web-intelligence/reconcile_product_feed`](nevermined/web_reconcile_product_feed.json) | Store listings versus catalog feed | 0.05 |
| [`/v1/web-intelligence/recurring_website_quality_review`](nevermined/web_recurring_website_quality_review.json) | Website audit changes between snapshots | 0.05 |
| [`/v1/web-intelligence/review_https_headers`](nevermined/web_review_https_headers.json) | HTTPS headers and TLS configuration review | 0.005 |
| [`/v1/web-intelligence/validate_hreflang`](nevermined/web_validate_hreflang.json) | Hreflang checks for international SEO | 0.010 |
| [`/v1/web-intelligence/validate_migration_map`](nevermined/web_validate_migration_map.json) | Redirect mapping before a site migration | 0.05 |
| [`/v1/web-intelligence/validate_product_feed`](nevermined/web_validate_product_feed.json) | Product feed quality before submission | 0.05 |
| [`/v1/web-intelligence/validate_structured_data`](nevermined/web_validate_structured_data.json) | Product and organization structured markup | 0.05 |
| [`/v1/web-intelligence/website_health_audit`](nevermined/web_website_health_audit.json) | Website audit for SEO, accessibility and broken links | 0.05 |
| [`/v1/web-intelligence/website_release_migration_qa`](nevermined/web_website_release_migration_qa.json) | Website migration checks for redirects and lost pages | 0.05 |

### Commerce Intelligence

| POST path and contract | Outcome | USDC |
|---|---|---:|
| [`/v1/commerce-intelligence/allocate_landed_cost`](nevermined/commerce_allocate_landed_cost.json) | Landed costs by item | 0.05 |
| [`/v1/commerce-intelligence/assess_inventory`](nevermined/commerce_assess_inventory.json) | Inventory stock coverage and reorder planning | 0.05 |
| [`/v1/commerce-intelligence/audit_commercial_performance`](nevermined/commerce_audit_commercial_performance.json) | Sales and margin analysis by performance driver | 0.05 |
| [`/v1/commerce-intelligence/audit_pricing_promotion`](nevermined/commerce_audit_pricing_promotion.json) | Promotion analysis after discounts and returns | 0.05 |
| [`/v1/commerce-intelligence/check_purchase_invoice`](nevermined/commerce_check_purchase_invoice.json) | Supplier invoice reconciliation by order line | 0.05 |
| [`/v1/commerce-intelligence/check_settlement`](nevermined/commerce_check_settlement.json) | Merchant payout reconciliation | 0.05 |
| [`/v1/commerce-intelligence/explain_net_sales`](nevermined/commerce_explain_net_sales.json) | Gross to net sales reconciliation | 0.05 |
| [`/v1/commerce-intelligence/measure_return_drag`](nevermined/commerce_measure_return_drag.json) | Returns analysis and margin impact | 0.05 |
| [`/v1/commerce-intelligence/measure_stock_cover`](nevermined/commerce_measure_stock_cover.json) | Inventory coverage in days at supplied demand | 0.05 |
| [`/v1/commerce-intelligence/review_commercial_change`](nevermined/commerce_review_commercial_change.json) | Margin threshold breaches across periods | 0.05 |
| [`/v1/commerce-intelligence/review_procurement`](nevermined/commerce_review_procurement.json) | Supplier delivery and invoice dispute review | 0.05 |
| [`/v1/commerce-intelligence/review_product_profitability`](nevermined/commerce_review_product_profitability.json) | Product profitability and SKU margin analysis | 0.05 |
| [`/v1/commerce-intelligence/size_replenishment`](nevermined/commerce_size_replenishment.json) | Reorder quantities for inventory planning | 0.05 |

### Crypto Intelligence

| POST path and contract | Outcome | USDC |
|---|---|---:|
| [`/v1/crypto-intelligence/assess_liquidity_quality`](nevermined/crypto_assess_liquidity_quality.json) | Liquidity quality across quotes and pool reserves | 0.05 |
| [`/v1/crypto-intelligence/audit_agent_payments`](nevermined/crypto_audit_agent_payments.json) | Payment reconciliation for paid AI agent jobs | 0.05 |
| [`/v1/crypto-intelligence/audit_stablecoin_exposure`](nevermined/crypto_audit_stablecoin_exposure.json) | Stablecoin exposure and depeg risk review | 0.05 |
| [`/v1/crypto-intelligence/audit_token_watchlist`](nevermined/crypto_audit_token_watchlist.json) | Token screening from watchlist evidence | 0.05 |
| [`/v1/crypto-intelligence/check_token_controls`](nevermined/crypto_check_token_controls.json) | Token controls and conflicting attestations | 0.02 |
| [`/v1/crypto-intelligence/compare_venue_quotes`](nevermined/crypto_compare_venue_quotes.json) | Crypto price quotes across venues | 0.02 |
| [`/v1/crypto-intelligence/estimate_pool_impact`](nevermined/crypto_estimate_pool_impact.json) | Swap price impact from supplied pool reserves | 0.02 |
| [`/v1/crypto-intelligence/explain_position_change`](nevermined/crypto_explain_position_change.json) | Drivers of portfolio position changes | 0.02 |
| [`/v1/crypto-intelligence/match_payment_events`](nevermined/crypto_match_payment_events.json) | Payment receipt and event matching | 0.02 |
| [`/v1/crypto-intelligence/measure_holder_concentration`](nevermined/crypto_measure_holder_concentration.json) | Token ownership concentration | 0.02 |
| [`/v1/crypto-intelligence/measure_market_stress`](nevermined/crypto_measure_market_stress.json) | Funding and liquidation pressure | 0.02 |
| [`/v1/crypto-intelligence/measure_peg_gap`](nevermined/crypto_measure_peg_gap.json) | Stablecoin deviation from target price | 0.02 |
| [`/v1/crypto-intelligence/reconcile_balance_events`](nevermined/crypto_reconcile_balance_events.json) | Wallet balances versus recorded movements | 0.02 |
| [`/v1/crypto-intelligence/reconcile_bridge_legs`](nevermined/crypto_reconcile_bridge_legs.json) | Cross-chain transfer reconciliation | 0.02 |
| [`/v1/crypto-intelligence/reconcile_paid_jobs`](nevermined/crypto_reconcile_paid_jobs.json) | Paid analytical jobs versus receipts | 0.02 |
| [`/v1/crypto-intelligence/review_portfolio_change`](nevermined/crypto_review_portfolio_change.json) | Crypto portfolio analysis of price and balance changes | 0.05 |
| [`/v1/crypto-intelligence/screen_market_moves`](nevermined/crypto_screen_market_moves.json) | Unusual crypto price movements | 0.02 |
| [`/v1/crypto-intelligence/value_positions`](nevermined/crypto_value_positions.json) | Token position values from supplied prices | 0.02 |
