# Reconcile offers and agent deliveries

All examples are synthetic. Download the input and result pairs to inspect them offline for free. They do not execute a service.

## Check feed prices against product pages

> Your feed says €17.90. Your product page says €19.90. Which offer would the customer actually see? Compare a saved merchant feed with the matching Product markup. Get the row, the offer reference and separate price, currency and availability checks. Verify the variant and effective promotion before changing either source.

A merchandiser can use this before every upload. The check compares supplied records. It cannot determine which source is authoritative, predict approval, inspect rendered JavaScript or collect live prices.

**Free first look.** Compare [the exact Actor input](price-gap-input.json) with [its expected OUTPUT](price-gap-expected.json). Row one selects SKU Item on page a. The feed is a serialized JSON string inside payload, not a second file. The page carries EUR 19.90 in JSON-LD and the feed EUR 17.90. The engine reports mismatch rather than computing a monetary variance. Do not rely on top-level status or empty audit findings to infer agreement.

|Synthetic case|Price|Currency|Availability|
|---|---|---|---|
|[Control](agreement-input.json) • [result](agreement-expected.json)|agree|agree|agree|
|[Price only](price-gap-input.json) • [result](price-gap-expected.json)|mismatch|agree|agree|
|[USD 17.90 and out of stock](three-gaps-input.json) • [result](three-gaps-expected.json)|mismatch|mismatch|mismatch|

**Optional customer execution after accepting Apify charges.** Sign in to the [existing Web Actor](https://apify.com/axivor/axivor-web-intelligence). Open Input in JSON mode. Paste the complete price-gap input with operation and payload. Check the displayed price and spend cap before choosing one standard run. Inspect default key-value store OUTPUT → reconcile → rows → one. Check state compared, evidence ea and item a:1:2. Retain the run ID. If output is missing inspect the existing run and charge history before considering any additional run. Never send a payment header or external credentials. Use only nonconfidential, authorized evidence.

The Apify result event for this operation is $0.050. Check your plan for any separate platform costs.

## Audit agent payments against delivery

> Match supplied payment events, orders and delivery records by job. Identify paid jobs without a valid result, failed attempts, duplicate deliveries and unconfirmed payments. Inspect the evidence before requesting support. This operation does not move funds, verify a chain independently or retry a job.

**Developer example.** From the repository root run `python3 tutorials/run.py payments --show input` and `python3 tutorials/run.py payments --show expected` from the [Hub](https://github.com/0xSkipper81/axivor-intelligence-hub). The existing paired example corresponds to failed below. Compare to the alternative fixtures before integrating. The synthetic asset S uses its own integer units, unrelated to USDC or ApyHub atoms. Job1 is the successful control. Each job is five atomic units.

|Job2 evidence with exact files|Decision and job state|Confirmed paid / unresolved units across both|Interpretation|
|---|---|---|---|
|[Valid](delivered-input.json) · [result](delivered-expected.json)|observed / delivered|10 / 0|Both jobs have valid deliveries.|
|[Missing](missing-input.json) · [result](missing-expected.json)|review / paid_without_valid_result|10 / 5|No delivery record. Ask for the existing receipt and output.|
|[HTTP 200 error](failed-input.json) · [result](failed-expected.json)|review / paid_without_valid_result|10 / 5|Schema and outcome failed despite HTTP 200.|
|[Both success and failure](conflicting-input.json) · [result](conflicting-expected.json)|review / delivered|10 / 0|One valid delivery, failed_result still flagged. Preserve both attempts.|
|[Pending result](pending-input.json) · [result](pending-expected.json)|review / paid_without_valid_result|10 / 5|HTTP 202 does not prove delivery.|
|[Pending payment](unconfirmed-input.json) · [result](unconfirmed-expected.json)|unknown / unconfirmed|5 / 0|Second transfer not established. Zero unresolved does not clear the job.|
|[Two valid results](duplicate-input.json) · [result](duplicate-expected.json)|review / delivered|10 / 0|Duplicate delivery requires review. No proof of a second charge.|

**Optional paid analysis.** Use POST [audit_agent_payments](https://ax-x201-vgd7cd74bq-ew.a.run.app/payai/v1/crypto-intelligence/audit_agent_payments) with one complete input JSON. The PayAI route quotes 0.050 USDC on Base. Start unsigned. See [the buyer guide](../../axivor-kit/README.md).

Inspect decision, findings, metrics.by_asset and trace.jobs together. Stop on unknown, review or inconsistent evidence. An unsigned quote for the analysis would send the evidence to the gateway. Confirm customer consent and validate Base USDC 50,000 micro-units, exact PayAI resource and approved recipient using the existing client. Require separate explicit authorization. A receipt for buying this analysis is unrelated to payments in the supplied ledger. Never pay automatically, resend, fail over to CDP or infer a refund.
