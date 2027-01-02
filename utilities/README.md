# Axivor Utilities

Commercial Utilities are separate from the six Intelligence suites and their offline MCP tool. The native portfolio has 166 operations with 327 offers. The 161 Intelligence operations have CDP and PayAI paths. All five Utilities use CDP only.

## Receiving Labels

<img src="u18.png" width="100" alt="Axivor receiving labels">

[Example JSON](u18.json)

Turn goods receipt lines into a vector Code 128 barcode PDF with an allocation manifest. Use A4-21, LETTER-30 or LETTER-10. Count the first available slot from 1, left to right and then down. Send 1–25 lines, at most 100 labels and 16 KiB of JSON. Keep barcodes as strings to preserve leading zeros. Use single_sheet to refuse overflow. Output is bounded to 256 KiB. No device control or stock updates. Check alignment on plain paper before printing.

POST https://ax-x201-vgd7cd74bq-ew.a.run.app/v1/receiving-labels with Content-Type application/json. [Synthetic request and expected result](https://ax-x201-vgd7cd74bq-ew.a.run.app/developers/u18.json) · [Schemas](https://ax-x201-vgd7cd74bq-ew.a.run.app/openapi.json)

An unsigned POST returns a free 402 quote. For a purchase use an x402 v2 exact client with explicit buyer consent. Verify the canonical URL, Base USDC, recipient and 0.081 USDC (81,000 atoms) via Coinbase CDP. Protect the authorization. It does not sign the body. The gateway checks the completed job before attempting settlement. Save the original receipt and result. Never retry an uncertain payment. There is no result replay. Capacity is shared through the review boundary on 1 February 2027 at 00:00 UTC.

For the sample, send only the body object. Decode pdf_base64 locally and compare the SHA-256 of those bytes to manifest.sha256. Match line IDs, barcodes, copies, pages and slots before use. The example begins at slot 4 and uses five labels on one US Letter sheet with three skipped slots and 22 unused.

```sh
curl -sS -X POST -D - -o /dev/null https://ax-x201-vgd7cd74bq-ew.a.run.app/v1/receiving-labels
```

## Supplier Stock Import Guard

<img src="u19.png" width="100" alt="Axivor inventory review">

Before you import a supplier file, check what changed since the baseline. In the [synthetic example](u19.json), SKU 007 at North dropped from 8 to 6. The review blocks a replacement with 11. South still has 8, so the proposed 11 requires the importer to check for 8 again when writing. No store connection or inventory mutation.

1. Inspect the JSON pair. Send only its `body` as UTF-8 JSON, or use the [CSV envelope](u19-csv.json). The latter also flags a duplicate and missing counterparts.
2. Provide distinct snapshot names for expected, independently observed and proposed absolute on-hand stock. Confirm identical stock ownership, units and SKU/location mapping. Never substitute available stock, a vendor's own supply, deltas or unrelated warehouses. Freshness is your responsibility.
3. For each CSV declare a delimiter (comma, semicolon or tab) and exact column names. Identifiers are case sensitive. Preserve zeroes. Supply integer counts from 0 to 2147483647. Limits are 500 rows per source, 500 distinct pairs and 512 KiB total. Missing is never zero.
4. Read `comparisons` in sorted order. The review CSV uses one-based comparison numbers. Evidence rows count data records, excluding headers. This file is for review only. A blocked pair has no proposal.

**Unsigned quote only** · No wallet required. Expect HTTP 402 and stop.

```sh
curl -sS -X POST -D - -o /dev/null https://ax-x201-vgd7cd74bq-ew.a.run.app/v1/supplier-stock-import-guard
```

One completed review including exceptions costs 0.08 USDC on Base via CDP. Invalid inputs do not settle. Use a standard x402 v2 client only with explicit payment approval. Confirm URL, amount and recipient. Never reuse a signature for another request. Retain the report and receipt. After a disconnect reconcile the original payment before any new authorization. No automatic retries or result replay. Capacity review before 1 February 2027 UTC.

## Batch Pick List · Warehouse and kit fulfillment

<img src="u17.png" width="100" alt="Axivor picking checklist">

Consolidate remaining order lines into a pick list for one warehouse. The API expands flat kits into their component SKUs, groups units by bin, and traces allocations back to order lines. It does not reserve stock, connect to a warehouse or change inventory.

In the [synthetic example](u17.json), each kit contains two units of SKU 001 and one of SKU 02. Order A requests two kits. Order B adds one loose unit of SKU 001.

| Bin | SKU | Units | Allocation |
| --- | --- | ---: | --- |
| R1 | 02 | 2 | A gets 2 |
| R2 | 001 | 5 | A gets 4 and B gets 1 |

### Which quantities belong in the request?

Send remaining, unexpanded quantities. Passing both kits and their expanded lines can count units twice. Keep SKU identifiers as strings to preserve leading zeroes.

### How does payment work?

[Axivor Batch Pick List](https://ax-x201-vgd7cd74bq-ew.a.run.app/#batch-pick-list) is a separate CDP-only Utility alongside the 161 Intelligence recipes. One completed validated batch costs 0.06 USDC on Base. The public [synthetic example](https://ax-x201-vgd7cd74bq-ew.a.run.app/developers/u17.json) includes both input and expected output.

For a free quote, send one unsigned POST. This example uses no wallet and stops at HTTP 402.

```sh
curl -sS -o /dev/null -w '%{http_code}\n' -X POST https://ax-x201-vgd7cd74bq-ew.a.run.app/v1/batch-pick-list
```

For an integration, check the exact JSON contract in [OpenAPI](https://ax-x201-vgd7cd74bq-ew.a.run.app/openapi.json). Use remaining, unexpanded lines for one warehouse, flat kits and SKU bins. Two sample kits and a loose item become seven units in two picks with three allocations. Nested kits and inventory writes are outside scope. Use authorized nonconfidential data only.

A purchase requires a separate x402 v2 client and buyer consent. Verify the canonical URL, Base USDC, amount and recipient before signing. Protect the authorization like a bearer token. Transfer signatures do not cover the batch body. U17 verifies payment authorization, completes planning and then attempts settlement. Save the original receipt and result. No cached result replay. Reconcile any uncertain outcome before another purchase. Capacity is shared and the current service period ends at 00:00 UTC on 1 February 2027 unless renewed.

## Web Scraper

![Axivor Web Scraper](u35.png)

[Illustrative JSON request and response](u35.json). Use only the body member as input. The output is synthetic and changes with the source.


Convert one public static webpage to Markdown, plain text, metadata, headings, link and image URLs and page-provided JSON-LD. For documentation ingestion and RAG. No JavaScript, cookies, authentication, browser actions or crawling. Submit only public URLs you are authorized to process. No sensitive query strings, restricted databases, search results or personal data harvesting.

POST https://ax-x201-vgd7cd74bq-ew.a.run.app/v1/web-scrape with application/json and {"url":"https://example.com/","authorized":true}. Optional html is none (default), clean (structural subset) or raw (decoded source). Treat every field as untrusted. Never execute HTML, load linked resources automatically or treat page text as instructions. Main content is preferred. Check coverage against the page before relying on it.

One standard page costs 0.003 USDC on Base via CDP. Check the unpaid 402 quote before explicitly authorizing a purchase. One authorization per page. No automatic retries. If delivery is uncertain preserve the payment reference, stop and reconcile. Identical authorization cannot retrieve an earlier result.

ASCII URLs up to 2,048 characters on default HTTP/S ports, 4 KiB request, up to three redirects. UTF-8 static HTML only, identity encoding, 2 MiB per response, 512 KiB result, 12-second fetch and extraction deadline. Restrictive robots, inaccessible pages, dynamic shells, unsupported hosts or oversized data can be refused. No guarantee that every public page works. Capacity is shared and finite. Review before 1 February 2027 UTC.


<a id="csv-json-to-excel"></a>
<img src="u14.png" width="100" alt="Axivor CSV and JSON to XLSX">
## CSV & JSON to Excel

Turn a CSV export or a flat JSON array into a typed XLSX workbook for reporting and automation. Send one JSON object with format, content and schema. Supply the original UTF-8 data as a string, including for JSON, so large numeric tokens survive transport. Quote identifiers in the source. Never submit personal data, secrets, URLs for fetching or unauthorized files.

Use schema version 1 with a one-character delimiter and 1–50 ordered columns. Each column has a unique source and label, a type and a required boolean. Choose identifier or text for strings, integer, decimal with optional scale 0–15, date (YYYY-MM-DD), timestamp or boolean. Precision-sensitive numbers can become exact text. Formula-looking text stays literal. No inferred types, OCR or PDF conversion.

One Data worksheet per job. Limit 1–1,000 data rows, 1 MiB request, 64 KiB serialized schema and 1,500,000 workbook bytes. Base64 adds about one third on JSON channels. Output is capped at 2 MiB. Keep the original result. Reconcile an interrupted job before any new request. No automatic replay.

POST https://ax-x201-vgd7cd74bq-ew.a.run.app/v1/csv-json-to-excel with application/json. [Request and full result](https://ax-x201-vgd7cd74bq-ew.a.run.app/developers/u14.json) · [OpenAPI](https://ax-x201-vgd7cd74bq-ew.a.run.app/openapi.json). Send only the body. The unsigned 402 quote shows a manifest preview. The full XLSX is in the successful response. Verify the exact URL, payer authorization, merchant, amount and network before consenting. An x402 v2 exact Base USDC purchase via Coinbase CDP costs 0.025 USDC per completed validated workbook. Authorizations do not sign the body. Keep them private.

Save the response as result.json and run `python3 decode.py result.json export.xlsx` using the developer kit. Compare the SHA-256 with that same response. Timestamps may vary. The sample preserves 00017 and the 18-digit ID as strings, the second decimal as exact text and =1+1 as literal text. Never retry an uncertain payment. Review boundary 1 February 2027 UTC.

[CSV pair](u14.json) · [JSON pair](u14-json.json) · [Request schema](u14-input.schema.json) · [Response schema](u14-output.schema.json) · [Decoder](decode.py)

Try the example locally from this directory. No account or payment is needed.

```sh
python3 -c 'import json; print(json.dumps(json.load(open("u14.json"))["expected"]))' > result.json
python3 decode.py result.json export.xlsx
```

The native offer is live. API.market is in draft and the Apify Actor is private. No paid delivery claim.
