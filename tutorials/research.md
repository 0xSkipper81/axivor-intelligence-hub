# Verify a fee claim against conflicting evidence

An EU price comparison is about to publish “Atlas costs USD 12 per month.” Use `verify_claim` to test whether the supplied records support that sentence.

## Reproduce with synthetic records

Run from the [Hub root](../README.md) with Python 3.10+. These commands print the inputs, recompute selected facts and display the bundled report. No API account or network is needed.

```sh
python3 tutorials/run.py research --show input
python3 tutorials/run.py research
python3 tutorials/run.py research --show markdown
```

## Read the evidence

Compare subject, fee field, currency, billing period and region before comparing values. Record fee-a at row/1 on 12 December 2026 says USD 12. Record fee-b at row/1 on 13 December says USD 19 for the same scope.

As of 26 December the two records yield one match and one disagreement. The verdict is **mixed**, status partial, coverage 0 of 1 supported claims. Two records retrieved do not equal one claim verified. A later observation date alone does not establish when the fee took effect.

## Decide what to do

Do not publish either figure as definitive. Cite both and request the applicable plan tier, effective dates and authoritative fee schedule. If the records describe different tiers, narrow the claim before comparing them again.

Use the workflow for evidence reconciliation. It operates on the supplied records here. It cannot independently authenticate the publisher or prove the current public price.

## Check the live price before authorizing a purchase

Each workflow here costs **0.050 USDC per call** on Coinbase CDP (Base), PayAI (Base) or Sponge (Base or Solana). Free local examples cost zero. Choose one channel per invocation.

Optional unsigned POST with the synthetic input. Expect HTTP 402 and 50,000 atomic units on Base. Substitute `payai` for `cdp` to choose PayAI.

```sh
python3 axivor-kit/quote.py verify_claim cdp
```

Sponge uses separate POST endpoints and its own payment flow. [verify_claim on Sponge](https://api.paysponge.com/x402/purchase/svc_dcqr290qys2vk9e0w/v1/research-intelligence/verify_claim).

For a real decision, follow the [review and purchase steps](README.md#authorize-one-call) with authorized data. Settlement can precede delivery. Reconcile any uncertain outcome before retrying.

[Choose another problem](README.md) · [Framework adapters](../frameworks/README.md)
