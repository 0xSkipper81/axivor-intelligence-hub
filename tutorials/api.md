# Detect a breaking API change before deployment

The example invoice still passes a smoke test. A ledger client depends on a field the new OpenAPI contract permits the server to omit. Use `audit_api_release` before promoting the build.

## Reproduce with synthetic records

Run from the [Hub root](../README.md) with Python 3.10+. These commands print the inputs, recompute selected facts and display the bundled report. No API account or network is needed.

```sh
python3 tutorials/run.py api --show input
python3 tutorials/run.py api
python3 tutorials/run.py api --show markdown
```

## Read the evidence

For GET /invoices, compare the 200 application/json response schemas. Version 1 requires id and total. Version 2 still declares both strings but requires only id. The runner constructs a counterexample, `{"id":"SYN-1"}`. It satisfies the new required-field list and violates the old one.

Two consumers are declared. The storefront needs id and remains covered. The ledger needs total and loses its guarantee. **Block this release.** A passing example cannot establish what every permitted response will contain.

## Decide what to do

Keep total required until the ledger handles its absence, or migrate that consumer behind a version boundary. Add a missing-total case to CI. Do not extend the verdict to clients absent from the supplied dependency list.

Choose `compare_api_surface` for a structural diff alone (0.020 USDC on direct Base routes). Choose the workflow when a release decision depends on affected consumers.

## Check the live price before authorizing a purchase

Each workflow here costs **0.050 USDC per call** on Coinbase CDP (Base), PayAI (Base) or Sponge (Base or Solana). Free local examples cost zero. Choose one channel per invocation.

Optional unsigned POST with the synthetic input. Expect HTTP 402 and 50,000 atomic units on Base. Substitute `payai` for `cdp` to choose PayAI.

```sh
python3 axivor-kit/quote.py audit_api_release cdp
```

Sponge uses separate POST endpoints and its own payment flow. [audit_api_release on Sponge](https://api.paysponge.com/x402/purchase/svc_dcq4758k086ynmzr8/v1/api-intelligence/audit_api_release).

For a real decision, follow the [review and purchase steps](README.md#authorize-one-call) with authorized data. Settlement can precede delivery. Reconcile any uncertain outcome before retrying.

[Choose another problem](README.md) · [Framework adapters](../frameworks/README.md)
