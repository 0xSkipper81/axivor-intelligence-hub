# Axivor Intelligence Hub

[Compare product feed prices and audit paid jobs with missing results](tutorials/reconciliation/README.md) · 10 free synthetic examples

**Turn evidence into decisions. Give your agents the tools to check, reconcile and explain.**

[Axivor](https://axivor.eu) · [Live tool catalog](https://ax-x201-vgd7cd74bq-ew.a.run.app/) · [Developer quickstart](axivor-kit/README.md) · [Nevermined contracts and unsigned quote](NEVERMINED.md) · [OpenAPI](https://ax-x201-vgd7cd74bq-ew.a.run.app/openapi.json)

![166 native operations](https://img.shields.io/badge/native_operations-166-00BCD4)
![36 workflows](https://img.shields.io/badge/workflows-36-8B5CF6)
![REST](https://img.shields.io/badge/API-REST-1677FF)
![MCP](https://img.shields.io/badge/protocol-MCP-333333)
![x402](https://img.shields.io/badge/payments-x402%20%2F%20USDC-2775CA)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![M8ven Score](https://m8ven.ai/badge/mcp/0xskipper81-axivor-intelligence-hub-vfcpku?v=0a12f05603d3c9aa5c1ef6a703edf295)](https://m8ven.ai/mcp/0xskipper81-axivor-intelligence-hub-vfcpku?s=readme)

[Receiving Labels](utilities/README.md#receiving-labels) turns goods receipts into A4 or US Letter Code 128 barcode PDFs. Continue a partial sheet and trace each label to its source. A completed validated job costs 0.081 USDC on Base via CDP. [Five-label example](utilities/u18.json)

[CSV & JSON to Excel](utilities/README.md#csv-json-to-excel) creates a typed XLSX workbook that keeps identifiers like 00017 intact. One validated conversion costs 0.025 USDC on Base via CDP. [CSV](utilities/u14.json) · [JSON](utilities/u14-json.json)

[Web Scraper](utilities/README.md#web-scraper) turns one permitted static webpage into Markdown, text, HTML and structured data for 0.003 USDC on Base via CDP. No JavaScript rendering.

[Supplier Stock Import Guard](utilities/README.md#supplier-stock-import-guard) checks inventory CSV or JSON for stale counts and missing or repeated SKU/location pairs. One completed review costs 0.08 USDC on Base via CDP. [Synthetic request and report](utilities/u19.json)

**[Axivor Utilities · Batch Pick List](utilities/README.md)** turns order lines, flat kits and SKU bins into a warehouse pick list for 0.06 USDC per completed validated batch via CDP on Base. [Synthetic JSON](utilities/u17.json) · [Live catalog](https://ax-x201-vgd7cd74bq-ew.a.run.app/#batch-pick-list)

Axivor Intelligence comprises six analytical suites for AI agents, developers and teams. Use a narrow check when you have one question, or an integrated workflow when you need an evidence-linked decision. Every operation in this repository has a synthetic request and expected result you can inspect before purchasing.

[![Axivor Recipes on Glama](https://glama.ai/mcp/servers/0xSkipper81/axivor-intelligence-hub/badges/score.svg)](https://glama.ai/mcp/servers/0xSkipper81/axivor-intelligence-hub)
[![Axivor Recipes (offline examples) MCP server](https://mcprush.com/badge/axivor-recipes-offline-examples-mcp/card.svg)](https://mcprush.com/to/axivor-recipes-offline-examples-mcp?ref=badge)
[![Axivor Web Intelligence MCP on mcprush](https://mcprush.com/badge/axivor-web-intelligence-mcp/score.svg)](https://mcprush.com/to/axivor-web-intelligence-mcp?ref=badge)
[![Axivor Intelligence on x402-list](https://x402-list.com/badge/axivor-intelligence.svg)](https://x402-list.com/services/axivor-intelligence?utm_source=badge&utm_medium=referral&utm_campaign=embed)

**Start free** · [Six executable tutorials](tutorials/README.md) · [OpenAI Agents, LangChain and Google ADK](frameworks/README.md) · [Glama listing](https://glama.ai/mcp/servers/0xSkipper81/axivor-intelligence-hub) · [Request a quote and review a purchase](tutorials/README.md#authorize-one-call)

## First run in a terminal

Use Git and Python 3.10+ in a fresh directory. On Windows substitute `py -3` for `python3`. No package install, API key or wallet is needed.

```sh
git clone --depth 1 https://github.com/0xSkipper81/axivor-intelligence-hub.git
cd axivor-intelligence-hub
python3 tutorials/run.py
```

Choose one local check. It recomputes selected facts from a bundled sample. Each workflow below is listed at **0.05 USDC on Base** for a real call via CDP or PayAI. The local check is free.

| Customer decision | Free local check | Workflow | Narrower task |
|---|---|---|---|
| [Review website performance before release](tutorials/web.md) | `python3 tutorials/run.py web` | `website_health_audit` | HTTP timing alone · `analyze_http_delivery` (0.05 USDC) |
| [Reconcile a database migration](tutorials/migration.md) | `python3 tutorials/run.py migration` | `reconcile_datasets` | missing or extra keys only · `compare_key_sets` (0.05 USDC) |
| [Check API compatibility for a client](tutorials/api.md) | `python3 tutorials/run.py api` | `audit_api_release` | surface changes without client impact · `compare_api_surface` (0.020 USDC) |
| [Explain a product margin shortfall](tutorials/commerce.md) | `python3 tutorials/run.py commerce` | `review_product_profitability` | return impact only · `measure_return_drag` (0.05 USDC) |
| [Explain crypto portfolio changes](tutorials/portfolio.md) | `python3 tutorials/run.py portfolio` | `review_portfolio_change` | one position · `explain_position_change` (0.02 USDC) |
| [Verify a claim against conflicting evidence](tutorials/research.md) | `python3 tutorials/run.py research` | `verify_claim` | conflict detection alone · `detect_claim_conflicts` (0.010 USDC) |
| [Reconcile agent payments with job delivery](tutorials/portfolio.md) | `python3 tutorials/run.py payments` | `audit_agent_payments` | job matching only · `reconcile_paid_jobs` (0.02 USDC) |

For migration expect **Missing B, unexpected C. A changed by EUR 0.01. Hold cutover.** Compare `python3 tutorials/run.py migration --show input` with `python3 tutorials/run.py migration --show expected`. Use `--show plan` for the recipe key, OpenAPI identifier, evidence limits and unsigned quote command in JSON.

### Optional online step

Only run a printed quote command if you agree to send the synthetic sample. For migration use `python3 axivor-kit/quote.py reconcile_datasets cdp`. A verified HTTP 402 confirms the offer. No analysis or payment occurs. If verification fails, stop and compare the latest [catalog](CATALOG.md). Never sign a changed offer automatically.

[Rehearse consent offline](tutorials/consent.md) before [authorizing one purchase](tutorials/README.md#authorize-one-call). Choose one channel. Settlement can precede delivery. Reconcile uncertain outcomes before retrying.

## Choose a suite

| Intelligence suite | Operations | Workflows | Example decision |
| --- | ---: | ---: | --- |
| [Web](CATALOG.md#web-intelligence) | 32 | 5 | Is a website ready for launch? |
| [Data](CATALOG.md#data-intelligence) | 34 | 6 | Which records failed a migration? |
| [API](CATALOG.md#api-intelligence) | 21 | 5 | Which client could a release break? |
| [Commerce](CATALOG.md#commerce-intelligence) | 22 | 6 | Why did product margin fall? |
| [Crypto](CATALOG.md#crypto-intelligence) | 19 | 5 | What changed in a portfolio or payment history? |
| [Research](CATALOG.md#research-intelligence) | 33 | 9 | What does the available evidence support? |
| **Intelligence total** | **161** | **36** | |

See the [full catalog](CATALOG.md) for all operations and indicative CDP/PayAI prices. The current live quote is authoritative.

## Start small

For CSV syntax try [inspect_delimited_text](CATALOG.md#data-intelligence) at 0.005 USDC. For HTML conversion use [html_to_markdown](CATALOG.md#web-intelligence) at 0.006. For API surface differences use [compare_api_surface](CATALOG.md#api-intelligence) at 0.020. These prices apply to direct Base CDP and PayAI offers. Check the unsigned quote first. See [decision examples](DECISIONS.md) before choosing a broader workflow.

## Integrate with your agent

- **REST / OpenAPI:** [live specification](https://ax-x201-vgd7cd74bq-ew.a.run.app/openapi.json). Inspect the selected operation's input schema before submitting authorized data.
- **Local MCP:** the [offline MCP recipe server and bundle](mcp/README.md) exposes one read-only tool for browsing synthetic examples. [Setup instructions](axivor-kit/README.md#local-mcp-client).
- **Agent skill:** [Axivor Intelligence](skills/axivor-intelligence/SKILL.md), a self-contained operation-selection guide with explicit quote and payment boundaries. Review it before installing.
  - Preview available skills: `npx skills add 0xSkipper81/axivor-intelligence-hub --list` (runs the third-party skills CLI; does not install the skill).
- **x402:** [Python and JavaScript quote clients](axivor-kit/README.md#try-it-in-a-minute) plus an [optional single-purchase example](axivor-kit/README.md#optional-paid-integration-for-developers). No signer or wallet is bundled.
- **Machine-readable discovery:** [161 recipes](axivor-kit/recipes.json) and [agent-readable index](llms.txt).

### Use the skill with a compatible agent

After reviewing the [skill](skills/axivor-intelligence/SKILL.md), run this command only if you want to install it. Choose your target agent and review its permissions. The [Skills CLI](https://skills.sh/docs/cli) may report installation telemetry.

```sh
npx skills@1.12.2 add 0xSkipper81/axivor-intelligence-hub --skill axivor-intelligence
```

Try asking “Which supplied records would I need to compare two datasets by key? Show a synthetic example without making a network request.” Use a local checkout for offline examples.

## Inspect the offline server on Glama

Browse the tool schema and quality score on [Glama](https://glama.ai/mcp/servers/0xSkipper81/axivor-intelligence-hub). In [MCP Inspector](https://glama.ai/mcp/inspector), try `axivor_recipe` with `{"operation":"reconcile_datasets"}`. Use only public sample names in hosted tools. The server looks up a saved example and cannot buy analysis. For local-only use, follow the [framework guide](frameworks/README.md).

## Find Axivor

| Channel | Destination |
| --- | --- |
| Axivor | [Product website](https://axivor.eu) |
| Coinbase Agentic Market | [Axivor listing](https://agentic.market/services/ax-x201-vgd7cd74bq-ew-a-run-app) |
| x402scan | [Axivor server](https://www.x402scan.com/server/172c712d-7497-426e-ab7c-741792c19fe5) |
| x402 List | [Public listing and independent status monitoring](https://x402-list.com/services/axivor-intelligence) · 36 integrated workflows on Base USDC |
| Offline MCP | [Registry record](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.0xSkipper81%2Faxivor-recipes/versions/latest) · [Download version 1.0.0](https://github.com/0xSkipper81/axivor-intelligence-hub/releases/tag/recipes-v1.0.0) |
| Agent402 | [Machine-readable inventory](https://agent402.tools/api/index?seller=ax-x201-vgd7cd74bq-ew.a.run.app) · [Directory search](https://agent402.tools/marketplace/tools?q=ax-x201-vgd7cd74bq-ew.a.run.app) |
| Direct | [Full buyer catalog and developer kit](https://ax-x201-vgd7cd74bq-ew.a.run.app/#developers) |

Use one purchasing channel per intended invocation. Marketplace plans and prices may differ.

## Safety and evidence

All bundled records and results are synthetic, not live assessments. Never pass secrets, payment credentials, or unauthorized personal/customer records. Live source availability varies by operation. General web search, unrestricted blockchain acquisition, and trading execution are not offered by this kit.

A paid request requires separate buyer approval. Settlement can precede execution, so a failed request may still be charged. Reconcile an uncertain payment or missing result before any retry. Verify evidence coverage, assumptions and limitations even on HTTP 200.

## Verify the bundled examples

Run from the repository root:

```bash
python3 -m unittest discover -s tests -v
```

The checks are offline and never send payments or requests.

## Support and licensing

Questions about an integration? Use [Axivor contact](https://axivor.eu/contact/).

The public integration examples, code, documentation and agent skill in this repository are available under the [MIT License](LICENSE). The proprietary Axivor analytical engines, private implementation, hosted services and commercial APIs are not part of this repository or this license. Hosted usage continues to follow the applicable service and marketplace pricing and terms. Axivor branding and trademarks are not granted under the software license.
