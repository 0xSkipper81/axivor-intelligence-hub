# Axivor Utilities

Commercial Utilities are separate from the six Intelligence suites and their offline MCP tool. The native portfolio has 162 operations with 323 offers. The 161 Intelligence operations have CDP and PayAI paths. The first Utility uses CDP only.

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
