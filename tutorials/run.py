"""Recompute selected facts from public synthetic inputs. No network or wallet."""
import argparse
from decimal import Decimal as D
import json
from pathlib import Path

RECIPES = json.loads((Path(__file__).resolve().parents[1] / "axivor-kit/recipes.json")
                     .read_text(encoding="utf-8"))


def check(actual, expected):
    if actual != expected:
        raise ValueError(f"Evidence mismatch: calculated {actual!r}, expected {expected!r}")


def migration(b, out):
    def keyed(rows):
        index = {x["id"]: D(x["amount"]) for x in rows}
        check(len(index), len(rows))
        return index
    src, dst = (keyed(b["datasets"][k]["rows"]) for k in ("source", "target"))
    missing, extra = src.keys() - dst.keys(), dst.keys() - src.keys()
    delta = sum(dst.values()) - sum(src.values())
    changes = {k: dst[k] - src[k] for k in src.keys() & dst.keys() if dst[k] != src[k]}
    check((missing, extra, changes), ({"B"}, {"C"}, {"A": D("0.01")}))
    check(delta, D(out["result"]["pairedTotals"][0]["delta"]))
    check(out["metrics"]["violations"], 5)
    check(out["metrics"]["affectedRows"], 3)
    return f"Missing B, unexpected C. A changed by EUR {delta}. Hold cutover."


def api(b, out):
    def required(key):
        response = b[key]["paths"]["/invoices"]["get"]["responses"]["200"]
        return set(response["content"]["application/json"]["schema"]["required"])
    lost = required("base") - required("next")
    witness = {"id": "SYN-1"}
    check(required("next") <= witness.keys(), True)
    check(required("base") <= witness.keys(), False)
    clients = [c["id"] for c in b["consumers"]
               if any(n["required"] and n["pointer"][1:] in lost for n in c["needs"])]
    check((lost, clients), ({"total"}, ["ledger"]))
    check((out["decision"], out["impacted"]), ("block", clients))
    return "Block release. A valid v2 response can omit total, required by ledger."


def web(b, out):
    timing = b["options"]["observations"]["a"]["timing"]
    first, total = timing["first_byte_ms"], timing["total_ms"]
    check((first, total), (2100, 3100))
    check(sorted((f["rule"], f["location"], f["priority"]) for f in out["findings"]),
          [("delivery", "first", "P3"), ("delivery", "total", "P3")])
    return f"First byte {first} ms, then {total-first} ms to completion. Two P3 delivery flags."


def commerce(b, out):
    sale, ret = b["sales"][0], b["returns"][0]
    check(ret["line"], sale["id"])
    net = sale["qty"] * D(sale["list"]) - D(sale["discount"]) - D(ret["refund"])
    costs = D(sale["cost"]) + D(sale["fees"]) + D(ret["handling"])
    contribution = net - costs + D(ret["recovered"]) + D(ret["fee_credit"])
    gap = net * D(b["target"]) - contribution
    check(contribution, D(out["metrics"]["by_sku"][sale["sku"]]))
    check(gap, D(out["metrics"]["shortfall"]))
    return f"SKU A: EUR {net} net sales, {contribution} contribution, {gap:.2f} shortfall."


def portfolio(b, out):
    start, end = b["previous"], b["evidence"]
    a, z = (D(s["positions"][0]["units"]) for s in (start, end))
    p, q = (D(s["marks"][0]["usd"]) for s in (start, end))
    price, quantity = a * (q - p), (z - a) * q
    recorded = D(end["events"][0]["amount_atomic"]).scaleb(-end["assets"][0]["decimals"])
    residual = z - a - recorded
    check(price + quantity, z*q - a*p)
    check((price, quantity, residual), tuple(D(out["metrics"][k]) for k in
          ("price_effect_usd", "quantity_effect_usd", "unexplained_units")))
    return f"USD {price+quantity} change = {price} price + {quantity} quantity. Trace {residual} units."


def payments(b, out):
    e = b["evidence"]
    paid = {(x["chain"], x["tx"], x["index"]): int(x["amount_atomic"])
            for x in e["events"] if x["receipt"] == "success" and x["finality"] == "final"}
    good = {d["job"] for d in e["deliveries"] if d["http"] == 200 and
            d["schema_valid"] and d["outcome"] == "success"}
    unresolved = {}
    for order in e["orders"]:
        amount = paid[tuple(order["transfer_key"])]
        check(amount, int(order["amount_atomic"]))
        if order["id"] not in good:
            unresolved[order["id"]] = amount
    metrics = out["metrics"]
    check(sorted(unresolved), metrics["exceptions"])
    check(sum(unresolved.values()), int(metrics["unresolved_atomic"]))
    check(sum(paid.values()), int(metrics["paid_atomic"]))
    return f"Paid {sum(paid.values())} S atoms. Unresolved by job: {unresolved}. Do not retry."


def research(b, out):
    claim, = b["claims"]
    keys = ("subject", "field", "unit", "period", "region")
    comparisons = {}
    for source in b["sources"]:
        for fact in source["facts"]:
            if all(fact[k] == claim[k] for k in keys):
                comparisons[source["id"]] = "match" if fact["value"] == claim["value"] else "different"
    result, = out["result"]
    check(comparisons, {row["source"]: row["comparison"] for row in result["evidence"]})
    check(set(comparisons.values()), {"match", "different"})
    check((result["state"], out["status"]), ("mixed", "partial"))
    return "Mixed evidence. Keep both records and request effective dates before quoting the fee."


CASES = {
    "migration": ("reconcile_datasets", migration),
    "api": ("audit_api_release", api),
    "web": ("website_health_audit", web),
    "commerce": ("review_product_profitability", commerce),
    "portfolio": ("review_portfolio_change", portfolio),
    "payments": ("audit_agent_payments", payments),
    "research": ("verify_claim", research),
}


GUIDE = {
    'web': ('Review website performance before release', 'sampled pages and delivery timings', 'One observation cannot establish typical speed. No crawl.', 'analyze_http_delivery', 'HTTP timing alone', 'web_website_health_audit'),
    'migration': ('Reconcile a database migration', 'two exports, key and comparison policy', 'Only supplied rows and selected fields are compared.', 'compare_key_sets', 'missing or extra keys only', 'data_reconcile_datasets'),
    'api': ('Check API compatibility for a client', 'old and new specifications, consumers and test cases', 'Unlisted consumers can still break.', 'compare_api_surface', 'surface changes without client impact', 'api_audit_api_release'),
    'commerce': ('Explain a product margin shortfall', 'sales, returns, cost context and target', 'Keep periods, currencies and cost assumptions consistent.', 'measure_return_drag', 'return impact only', 'commerce_review_product_profitability'),
    'portfolio': ('Explain crypto portfolio changes', 'dated positions, marks and previous balances', 'Uses supplied snapshots. No wallet access or trading advice.', 'explain_position_change', 'one position', 'crypto_review_portfolio_change'),
    'research': ('Verify a claim against conflicting evidence', 'dated claims, question and sources', 'Missing or conflicting evidence can leave a claim unresolved.', 'detect_claim_conflicts', 'conflict detection alone', 'verify_claim'),
    'payments': ('Reconcile agent payments with job delivery', 'dated payment, job and delivery records', 'A payment alone cannot establish successful delivery.', 'reconcile_paid_jobs', 'job matching only', 'crypto_audit_agent_payments'),
}


def plan(case):
    name = CASES[case][0]
    task, evidence, limit, short, why, operation_id = GUIDE[case]
    r = RECIPES[name]
    return dict(task=task, operation=name, operationId=operation_id,
                sample_evidence=evidence, limitation=limit,
                synthetic_result=r["expected"]["markdown"],
                narrower=dict(operation=short, use_for=why, usdc=RECIPES[short]["usdc"]),
                usdc=r["usdc"], network="eip155:8453", routes=r["routes"],
                unsigned_example=f"python3 axivor-kit/quote.py {name} cdp",
                warning="Synthetic input only. A 402 is a quote. Require explicit payment approval.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", nargs="?", choices=[*CASES, "all"])
    parser.add_argument("--show", choices=["input", "expected", "markdown", "routes", "plan"])
    opts = parser.parse_args()
    if opts.case is None:
        if opts.show:
            parser.error("Choose a case or all before --show")
        for key, details in GUIDE.items():
            print(f"{details[0]} → python3 tutorials/run.py {key}")
        return
    if opts.show == "plan":
        print(json.dumps([plan(k) for k in GUIDE] if opts.case == "all" else plan(opts.case), indent=2))
        return
    for case in CASES if opts.case == "all" else [opts.case]:
        name, calculate = CASES[case]
        r = RECIPES[name]
        result = calculate(r["body"], r["expected"])
        if opts.show == "markdown":
            print(r["expected"]["markdown"])
        elif opts.show:
            print(json.dumps(r["body" if opts.show == "input" else opts.show], indent=2))
        else:
            print(f"{name} · synthetic · {result}")
            if opts.case != "all":
                guide = plan(case)
                print("Sample evidence ·", guide["sample_evidence"])
                print(guide["limitation"])
                print(f"Bundled price · {r['usdc']} USDC on Base · no network activity")
                print("Optional unsigned quote sends the sample ·", guide["unsigned_example"])


if __name__ == "__main__":
    main()
