# Axivor • first analytical request

Start with synthetic data. Pick one operation, check what the sample would tell you, then get a free quote. The local examples do not open a wallet. A valid HTTP 402 is a price offer. It contains no new analysis.

## Try it in a minute

Download the [kit](https://ax-x201-vgd7cd74bq-ew.a.run.app/developers/axivor-kit.zip), inspect the files and unzip. From the axivor-kit directory, run either command with Python 3.10+ or Node 22+. These clients need no package installation.

```sh
python3 quote.py reconcile_datasets cdp
node quote.mjs reconcile_datasets payai
```

Both commands make an unsigned POST with the same sample and expect 0.05 USDC on Base. They stop if the network, URL, recipient, asset or price differs. A changed offer requires fresh review. For a smaller check, try python3 quote.py inspect_delimited_text for 0.005 USDC. Use only one channel for a purchase.

## Choose a decision

| Task | Example name | What to inspect in the synthetic result |
|---|---|---|
| Decide whether a website can ship | website_health_audit | Complete sample coverage with two findings. Review the sections before release. |
| Check a migration by key | reconcile_datasets | Five violations across three affected rows. Inspect keys and totals. |
| Decide whether to deploy a changed API | audit_api_release | The change blocks the ledger client. Check its affected operations. |
| Explain a margin shortfall | review_product_profitability | Check return costs on A before changing price. One SKU misses target by EUR 4. |
| Explain a portfolio move | review_portfolio_change | The USD 70 increase includes a negative 20 price effect and a positive 90 quantity effect. Investigate 0.25 unexplained units. |
| Check a fee claim | verify_claim | The two eligible records conflict. Keep the verdict partial and cite both. |

To read a full example without sending a request, run the following in the kit directory.

```sh
python3 -c 'from quote import RECIPES; print(RECIPES["verify_claim"]["expected"]["markdown"])'
```

recipes.json includes all 161 request and response pairs, 36 workflow flags and six flagship flags. Compare the input with the operation schema in [OpenAPI](https://ax-x201-vgd7cd74bq-ew.a.run.app/openapi.json). Inputs are supplied evidence, with supported public record reads for Research. No blanket live search, account access or trading. Never pass customer secrets. Review coverage, missing inputs and uncertainty even on HTTP 200.

## Local MCP client

Unzip into the workspace so axivor-kit/recipes_mcp.py exists. Merge the servers entry from mcp.json into .vscode/mcp.json in VS Code. For desktop clients using mcpServers, use the example below and substitute the absolute path. Start this server only after reviewing its source. Ask for the axivor_recipe tool with operation audit_api_release. The response is labeled synthetic. This local server reads the bundled data only. It never submits requests, signs or purchases. Existing hosted MCPize subscriptions are separate.

```json
{"mcpServers":{"axivor-recipes":{"command":"python3","args":["-B","/absolute/path/axivor-kit/recipes_mcp.py"]}}}
```

## Optional paid integration for developers

The quote clients stop before signing. To buy one example use an existing buyer-controlled signer and the x402 SDK. Calling purchase with approval can spend real USDC. Settlement may precede delivery. Check the recipient independently. Never paste a private key into code or a chat. Install the dependencies only in your own project if you choose the paid integration.

```sh
npm install --save-exact @x402/core@2.17.0 @x402/evm@2.17.0
```

```js
import {x402Client} from '@x402/core/client'
import {ExactEvmScheme} from '@x402/evm/exact/client'
import {purchase} from './one-call.mjs'

// signer is your existing wallet adapter. confirmOnce displays the URL, body,
// network, asset, recipient and atomic units and returns true only after approval.
export async function reviewRelease(signer, confirmOnce) {
  const client = new x402Client().register('eip155:8453', new ExactEvmScheme(signer))
  return purchase('audit_api_release', 'cdp', client, confirmOnce)
}
```

For your own authorized data, adapt the body in a local copy of recipes.json and validate it against the live input schema before approval. The included expected output is only for the unchanged sample. Keep the body identical across both POST requests. A payment receipt header is a facilitator report. Reconcile settlement separately when needed. Save the receipt and result privately. On a timeout, missing receipt or failed delivery, stop and reconcile before any retry. Do not switch channels as a retry. If a proxy rejects long headers, use a client that accepts the complete x402 challenge and payment signature.

[SDK](https://github.com/x402-foundation/x402) · [Buyer catalog](https://ax-x201-vgd7cd74bq-ew.a.run.app/) · [VS Code MCP](https://code.visualstudio.com/docs/copilot/customization/mcp-servers)

## Web snapshots and absolute URLs

Set `request.origin` to the site, for example `https://axivor.eu`. For workflows, use `sample.request.origin`. Supply only the scheme, host and optional port. A page may instead carry a matching absolute `url` alongside its path, or an absolute URL in `path`. Use a separate snapshot per origin. A different scheme, port or subdomain is external. Without a site origin, relative links still resolve and absolute links remain unresolved. No URL is fetched. For synthetic report demonstrations only, set top-level `synthetic_demo` to true.

## U17 · Warehouse batch picking

[Axivor Batch Pick List](https://ax-x201-vgd7cd74bq-ew.a.run.app/#batch-pick-list) is a separate CDP-only Utility alongside the 161 Intelligence recipes. One completed validated batch costs 0.06 USDC on Base. The public [synthetic example](https://ax-x201-vgd7cd74bq-ew.a.run.app/developers/u17.json) includes both input and expected output.

For a free quote, send one unsigned POST. This example uses no wallet and stops at HTTP 402.

```sh
curl -sS -o /dev/null -w '%{http_code}\n' -X POST https://ax-x201-vgd7cd74bq-ew.a.run.app/v1/batch-pick-list
```

For an integration, check the exact JSON contract in [OpenAPI](https://ax-x201-vgd7cd74bq-ew.a.run.app/openapi.json). Use remaining, unexpanded lines for one warehouse, flat kits and SKU bins. Two sample kits and a loose item become seven units in two picks with three allocations. Nested kits and inventory writes are outside scope. Use authorized nonconfidential data only.

A purchase requires a separate x402 v2 client and buyer consent. Verify the canonical URL, Base USDC, amount and recipient before signing. Protect the authorization like a bearer token. Transfer signatures do not cover the batch body. U17 verifies payment authorization, completes planning and then attempts settlement. Save the original receipt and result. No cached result replay. Reconcile any uncertain outcome before another purchase. Capacity is shared and the current service period ends at 00:00 UTC on 1 February 2027 unless renewed.


## U19 · Supplier stock preflight

[Supplier Stock Import Guard](../utilities/README.md#supplier-stock-import-guard) checks inventory CSV or JSON for stale counts and missing or repeated SKU/location pairs. One completed review costs 0.08 USDC on Base via CDP. [Synthetic request and report](../utilities/u19.json) No store updates. Read the guide before authorizing payment.

## U35 · Web Scraper

[Web Scraper](../utilities/README.md#web-scraper) turns one permitted static webpage into Markdown, text, HTML and structured data for 0.003 USDC on Base via CDP. No JavaScript rendering.
