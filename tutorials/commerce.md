# Explain a product profitability shortfall after returns

A merchant sold ten units of A at EUR 12. The dashboard shows an apparent 30% contribution margin before returns. Use `review_product_profitability` to decide whether raising the price is justified.

## Reproduce with synthetic records

Run from the [Hub root](../README.md) with Python 3.10+. These commands print the inputs, recompute selected facts and display the bundled report. No API account or network is needed.

```sh
python3 tutorials/run.py commerce --show input
python3 tutorials/run.py commerce
python3 tutorials/run.py commerce --show markdown
```

## Read the evidence

Work through sale L1 and return R1. The input discount is a line amount. All amounts exclude tax.

| Calculation | EUR |
|---|---:|
| 10 × 12 less 20 discount | 100 |
| Less 20 refunded | 80 |
| 80 less 60 cost and 10 fees, plus 12 recovered, less 2 handling | 20 |
| 30% target on 80 net sales | 24 |
| Gap | 4 |

A earns 25% after the return. B contributes EUR 40, bringing combined contribution to EUR 60. The positive combined figure hides A’s shortfall.

## Decide what to do

Inspect handling and recovered cost first. Recovering another EUR 4 at unchanged net sales would close the gap. A EUR 4 increase in revenue changes the target too, so it is not an equivalent fix.

Use `explain_net_sales` when the disputed value is revenue. This workflow adds cost recovery and margin targets. Contribution excludes any overhead absent from the supplied data.

## Check the live price before authorizing a purchase

Each workflow here costs **0.050 USDC per call** on Coinbase CDP (Base), PayAI (Base) or Sponge (Base or Solana). Free local examples cost zero. Choose one channel per invocation.

Optional unsigned POST with the synthetic input. Expect HTTP 402 and 50,000 atomic units on Base. Substitute `payai` for `cdp` to choose PayAI.

```sh
python3 axivor-kit/quote.py review_product_profitability cdp
```

Sponge uses separate POST endpoints and its own payment flow. [review_product_profitability on Sponge](https://api.paysponge.com/x402/purchase/svc_dcq47707rwv9w7t3w/v1/commerce-intelligence/review_product_profitability).

For a real decision, follow the [review and purchase steps](README.md#authorize-one-call) with authorized data. Settlement can precede delivery. Reconcile any uncertain outcome before retrying.

[Choose another problem](README.md) · [Framework adapters](../frameworks/README.md)
