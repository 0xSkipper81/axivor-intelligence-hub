# Reconcile datasets after a database migration

The migration dashboard says two rows in and two rows out. Finance sees a one-cent drift. Can you approve cutover? Use `reconcile_datasets` to check identities before comparing totals.

## Reproduce with synthetic records

Run from the [Hub root](../README.md) with Python 3.10+. These commands print the inputs, recompute selected facts and display the bundled report. No API account or network is needed.

```sh
python3 tutorials/run.py migration --show input
python3 tutorials/run.py migration
python3 tutorials/run.py migration --show markdown
```

## Read the evidence

| Key | Source EUR | Target EUR | Finding |
|---|---:|---:|---|
| A | 10.10 | 10.11 | Changed |
| B | 19.20 | absent | Missing |
| C | absent | 19.20 | Unexpected |

The declared key is id. B and C cancel in the aggregate even though their identities differ. The source totals 29.30 and the target 29.31. Only A matches by key. The paired difference is also 0.01.

The report counts **five violations across three affected rows**. The two balance checks describe aggregate effects. Counting them as two extra bad records overstates the repair effort.

## Decide what to do

Hold cutover. Inspect the B-to-C mapping and compare the rounding rules for A. Reconcile from the same snapshot after correction. Restoring A alone would make the totals equal while leaving the key mismatch.

For a malformed CSV start with `inspect_delimited_text` (0.005 USDC on direct Base routes). A syntax check cannot prove the migration preserved identities.

## Check the live price before authorizing a purchase

Each workflow here costs **0.050 USDC per call** on Coinbase CDP (Base), PayAI (Base) or Sponge (Base or Solana). Free local examples cost zero. Choose one channel per invocation.

Optional unsigned POST with the synthetic input. Expect HTTP 402 and 50,000 atomic units on Base. Substitute `payai` for `cdp` to choose PayAI.

```sh
python3 axivor-kit/quote.py reconcile_datasets cdp
```

Sponge uses separate POST endpoints and its own payment flow. [reconcile_datasets on Sponge](https://api.paysponge.com/x402/purchase/svc_dcq473ghpxn55ty78/v1/data-intelligence/reconcile_datasets).

For a real decision, follow the [review and purchase steps](README.md#authorize-one-call) with authorized data. Settlement can precede delivery. Reconcile any uncertain outcome before retrying.

[Choose another problem](README.md) · [Framework adapters](../frameworks/README.md)
