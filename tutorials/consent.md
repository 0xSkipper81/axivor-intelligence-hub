# Test a buyer's spending boundary without a wallet

A migration agent suggests reconciling two tables. Can it spend after the operator declines, or retry when delivery lacks a receipt? Rehearse both cases locally with Node.js 22+ from the repository root.

```sh
node tests/consent.mjs
```

Expect seven workflows on two paths. [The test](../tests/consent.mjs) injects a fixture transport and a counting mock signer into the [same client](../axivor-kit/one-call.mjs) a buyer can integrate. No dependencies, network, keys or tokens are required.

| Simulated event | What to assert |
| --- | --- |
| HTTP 402 and buyer declines | No signature and no paid request |
| Buyer confirms the exact offer | One mock signature, one submission, expected JSON |
| Delivery lacks a receipt | Stop and reconcile before any retry |
| Quote changes to one atomic unit | Reject even a lower price, without signing |

Try replacing `go(false)` with `go("yes")` in a scratch copy next to the test. The cancellation assertion still passes because the client requires literal boolean true. A model's answer must never supply that decision. Keep mock data and the fixture recipient out of live clients.

For the next step, [inspect the migration inputs](migration.md). An optional unsigned quote sends the synthetic body over the network. Only proceed to [a real call](README.md#authorize-one-call) with trusted human approval. Settlement can precede delivery.
