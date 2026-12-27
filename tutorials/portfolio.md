# Explain a portfolio change and reconcile paid agent jobs

The treasury rose USD 70 while its asset price fell. Separately, two prepaid jobs returned HTTP 200 but only one delivered a valid result. Treat these as separate investigations using `review_portfolio_change` and `audit_agent_payments`.

## Reproduce with synthetic records

Run from the [Hub root](../README.md) with Python 3.10+. These commands print the inputs, recompute selected facts and display the bundled report. No API account or network is needed.

```sh
python3 tutorials/run.py portfolio --show input
python3 tutorials/run.py portfolio
python3 tutorials/run.py portfolio --show markdown
python3 tutorials/run.py payments --show input
python3 tutorials/run.py payments
python3 tutorials/run.py payments --show markdown
```

## Read the evidence

### Attribute the change

The opening value is 2 × USD 100 = USD 200. Closing value is 3 × USD 90 = USD 270. Reprice the opening units first, giving 2 × (90 − 100) = −20. Value the additional unit at the closing price, adding 90. Total change equals 70. This is a balance change, not an investment return.

Asset A has two decimals. The one supplied inbound event covers 75 atomic units, or 0.75 units. The position increased by one. **0.25 units remain unexplained.**

### Reconcile payments against delivery

The separate synthetic asset S has two finalized five-atom transfers. Match each order by chain, transaction and event index. Both jobs have HTTP 200. Job2 fails the response schema and reports an error. Ten atoms were paid, zero were refunded and five remain unresolved. Never combine these fictional atoms with the actual USDC price of the workflow.

## Decide what to do

Check missing events, fees or rebases before attributing the position gap. Preserve job2’s receipt and response for reconciliation. Do not pay again or assume a refund. No wallet access or chain query is involved.

Choose the portfolio workflow for attribution or the payment workflow for failed deliveries. If only event matching is needed, consider `match_payment_events` (0.020 USDC on direct Base routes).

## Check the live price before authorizing a purchase

Each workflow here costs **0.050 USDC per call** on Coinbase CDP (Base), PayAI (Base) or Sponge (Base or Solana). Free local examples cost zero. Choose one channel per invocation. The two crypto workflows are independent. Buying both costs 0.100 USDC and requires two approvals.

Optional unsigned POST with the synthetic input. Expect HTTP 402 and 50,000 atomic units on Base. Substitute `payai` for `cdp` to choose PayAI.

```sh
python3 axivor-kit/quote.py review_portfolio_change cdp
python3 axivor-kit/quote.py audit_agent_payments cdp
```

Sponge uses separate POST endpoints and its own payment flow. [review_portfolio_change on Sponge](https://api.paysponge.com/x402/purchase/svc_dcq4rt88tb8mew980/v1/crypto-intelligence/review_portfolio_change) · [audit_agent_payments on Sponge](https://api.paysponge.com/x402/purchase/svc_dcq4rt88tb8mew980/v1/crypto-intelligence/audit_agent_payments).

For a real decision, follow the [review and purchase steps](README.md#authorize-one-call) with authorized data. Settlement can precede delivery. Reconcile any uncertain outcome before retrying.

[Choose another problem](README.md) · [Framework adapters](../frameworks/README.md)
