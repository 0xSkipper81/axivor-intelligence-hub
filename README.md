# Axivor Intelligence Hub

**Turn evidence into decisions. Give your agents the tools to check, reconcile and explain.**

[Axivor](https://axivor.eu) · [Live tool catalog](https://ax-x201-vgd7cd74bq-ew.a.run.app/) · [Developer quickstart](axivor-kit/README.md) · [OpenAPI](https://ax-x201-vgd7cd74bq-ew.a.run.app/openapi.json)

![161 operations](https://img.shields.io/badge/operations-161-00BCD4)
![36 workflows](https://img.shields.io/badge/workflows-36-8B5CF6)
![REST](https://img.shields.io/badge/API-REST-1677FF)
![MCP](https://img.shields.io/badge/protocol-MCP-333333)
![x402](https://img.shields.io/badge/payments-x402%20%2F%20USDC-2775CA)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

Axivor Intelligence comprises six analytical suites for AI agents, developers and teams. Use a narrow check when you have one question, or an integrated workflow when you need an evidence-linked decision. Every operation in this repository has a synthetic request and expected result you can inspect before purchasing.

[![Axivor Recipes on Glama](https://glama.ai/mcp/servers/0xSkipper81/axivor-intelligence-hub/badges/score.svg)](https://glama.ai/mcp/servers/0xSkipper81/axivor-intelligence-hub)

**Start free** · [Six executable tutorials](tutorials/README.md) · [OpenAI Agents, LangChain and Google ADK](frameworks/README.md) · [Glama listing](https://glama.ai/mcp/servers/0xSkipper81/axivor-intelligence-hub) · [Request a quote and review a purchase](tutorials/README.md#authorize-one-call)

From the repository root run `python3 tutorials/run.py migration` to see why two equal row counts can hide a broken migration. The offline checks need no API key or wallet.

## Choose a suite

| Intelligence suite | Operations | Workflows | Example decision |
| --- | ---: | ---: | --- |
| [Web](CATALOG.md#web-intelligence) | 32 | 5 | Is a website ready for launch? |
| [Data](CATALOG.md#data-intelligence) | 34 | 6 | Which records failed a migration? |
| [API](CATALOG.md#api-intelligence) | 21 | 5 | Which client could a release break? |
| [Commerce](CATALOG.md#commerce-intelligence) | 22 | 6 | Why did product margin fall? |
| [Crypto](CATALOG.md#crypto-intelligence) | 19 | 5 | What changed in a portfolio or payment history? |
| [Research](CATALOG.md#research-intelligence) | 33 | 9 | What does the available evidence support? |
| **Total** | **161** | **36** | |

## Try a sample before paying

Clone this public repository and inspect one synthetic example offline:

```bash
git clone https://github.com/0xSkipper81/axivor-intelligence-hub.git
cd axivor-intelligence-hub
python3 tutorials/run.py migration
python3 tutorials/run.py migration --show input
```

Expect `Missing B, unexpected C. A changed by EUR 0.01. Hold cutover.` Compare that decision with the two input tables. Keep this terminal at the repository root for the commands below.

**Stay offline** · [See the seven decisions](tutorials/README.md) or [rehearse a buyer refusing an x402 charge](tutorials/consent.md). Both use synthetic data without a wallet.

Request an **unsigned x402 quote** on Base using standard Python 3.10+ or Node.js 22+:

```bash
python3 axivor-kit/quote.py reconcile_datasets cdp
node axivor-kit/quote.mjs audit_api_release payai
```

The clients expect HTTP 402, verify the offer against the bundled price, resource, network, asset and recipient fingerprint, and stop before payment. If any offer changes, they stop for review. A quote is not a new analytical result.

## Six workflows worth exploring

| Workflow | Example insight (synthetic) |
| --- | --- |
| [`website_health_audit`](tutorials/web.md) | Two findings to review before release. |
| [`reconcile_datasets`](tutorials/migration.md) | Five violations across three affected rows. |
| [`audit_api_release`](tutorials/api.md) | A release change blocks the ledger client. |
| [`review_product_profitability`](tutorials/commerce.md) | One SKU misses its target by EUR 4. |
| [`review_portfolio_change`](tutorials/portfolio.md) | A USD 70 increase comprises a negative 20 price effect and positive 90 quantity effect. |
| [`verify_claim`](tutorials/research.md) | Two eligible records conflict; the verdict remains partial. |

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
