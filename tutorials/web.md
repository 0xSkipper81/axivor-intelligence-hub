# Audit website quality before production release

A storefront build has complete HTML and metadata evidence. Decide whether to investigate its delivery timings before rollout with `website_health_audit`.

## Reproduce with synthetic records

Run from the [Hub root](../README.md) with Python 3.10+. These commands print the inputs, recompute selected facts and display the bundled report. No API account or network is needed.

```sh
python3 tutorials/run.py web --show input
python3 tutorials/run.py web
python3 tutorials/run.py web --show markdown
```

## Read the evidence

The supplied page is /a. Find options.observations.a.timing in the input. The first byte arrives after **2,100 ms** and the total is **3,100 ms**. Subtract the first interval to isolate the remaining 1,000 ms.

The sample report has two P3 delivery findings, first and total, tied to the same evidence record ea. These intervals overlap. Adding 2,100 and 3,100 would double count time. Complete coverage of this sample says nothing about unobserved pages.

## Decide what to do

Compare the first-byte interval with cache and upstream timing records. For the remaining second, inspect response size and compression. Repeat with matched cache conditions before deciding whether to delay launch. The sample alone cannot identify the cause.

Use `review_https_headers` for a narrower header review (0.005 USDC on direct Base routes). Supply captured evidence for this workflow. It does not crawl your site.

## Check the live price before authorizing a purchase

Each workflow here costs **0.050 USDC per call** on Coinbase CDP (Base), PayAI (Base) or Sponge (Base or Solana). Free local examples cost zero. Choose one channel per invocation.

Optional unsigned POST with the synthetic input. Expect HTTP 402 and 50,000 atomic units on Base. Substitute `payai` for `cdp` to choose PayAI.

```sh
python3 axivor-kit/quote.py website_health_audit cdp
```

Sponge uses separate POST endpoints and its own payment flow. [website_health_audit on Sponge](https://api.paysponge.com/x402/purchase/svc_dcq46ygb6yx6nvx9m/v1/web-intelligence/website_health_audit).

For a real decision, follow the [review and purchase steps](README.md#authorize-one-call) with authorized data. Settlement can precede delivery. Reconcile any uncertain outcome before retrying.

[Choose another problem](README.md) · [Framework adapters](../frameworks/README.md)
