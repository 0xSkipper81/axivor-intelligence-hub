# Choose a decision before choosing an API

From a local [Hub checkout](../README.md), use Python 3.10+ to inspect synthetic inputs and recompute selected facts in each report. No account, payment or external packages are required. Run all seven demonstrations across six tutorials with `python3 tutorials/run.py all`. The checks explain the fixtures. They do not reproduce the proprietary engines.

Run `python3 tutorials/run.py` for the local menu. For one machine-readable decision, run `python3 tutorials/run.py api --show plan`. This prints synthetic Markdown, evidence needs, limitations, the OpenAPI ID, a narrower check and the unsigned command. It never runs the command. Use the same case with `--show expected` for the complete synthetic JSON.

| Problem | Local command | Decision |
|---|---|---|
| [Database migration](migration.md) | `python3 tutorials/run.py migration` | Hold cutover for missing and unexpected keys |
| [Breaking API change](api.md) | `python3 tutorials/run.py api` | Restore a guarantee needed by the ledger |
| [Website release](web.md) | `python3 tutorials/run.py web` | Separate first-byte latency from total time |
| [Product profitability](commerce.md) | `python3 tutorials/run.py commerce` | Trace a EUR 4 shortfall to the return |
| [Portfolio change](portfolio.md) | `python3 tutorials/run.py portfolio` | Separate repricing from position changes |
| [Paid job discrepancy](portfolio.md#reconcile-payments-against-delivery) | `python3 tutorials/run.py payments` | Identify a paid job with invalid delivery |
| [Conflicting evidence](research.md) | `python3 tutorials/run.py research` | Withhold an unsupported monthly fee claim |

## Inspect one request

```sh
python3 tutorials/run.py migration --show input
python3 tutorials/run.py migration --show expected
python3 tutorials/run.py migration --show routes
```

The first two commands return JSON for the synthetic request and expected response. The last prints the two direct URLs. Compare the input with the operation in [OpenAPI](https://ax-x201-vgd7cd74bq-ew.a.run.app/openapi.json). To try this inside an agent, use a [local MCP adapter](../frameworks/README.md).

## Authorize one call

1. Choose the narrowest suitable operation in the [catalog](../CATALOG.md). Each workflow on this page is 0.050 USDC per invocation on CDP, PayAI and Sponge. These are separate purchase paths. Other marketplaces have their own terms.
2. Run the tutorial's optional unsigned quote only for the chosen channel. The sample POST expects HTTP 402. No analysis has been delivered. Direct clients verify the exact URL, network, token, amount and payout fingerprint.
3. For your own data, prepare a private copy outside Git. Change only the selected entry's body in the local recipes.json and validate it against the input schema before sending. Sample outputs apply only to unchanged inputs. Never supply secrets. A quote sends the body to the selected service.
4. For direct Base payments, use the [one-call JavaScript example](../axivor-kit/README.md#optional-paid-integration-for-developers). Replace the example operation name with the one in your tutorial. Supply your own x402 client and a trusted confirmation UI. Review the exact body, URL, recipient, network, token and amount. Require an explicit buyer decision for every purchase. Keep the signer outside the model. For Sponge use its own x402 challenge and one supported chain.
5. Check the returned receipt, response schema, evidence coverage and decision. Reconcile ambiguous outcomes privately. Settlement may precede delivery. Never automatically retry or switch channels after a timeout.

To exercise refusal and receipt handling with a simulated client and no wallet, run `node tests/consent.mjs` with Node 22+.
