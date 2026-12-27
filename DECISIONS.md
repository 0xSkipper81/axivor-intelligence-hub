# Which check answers the question?

For a first evaluation, try [migration reconciliation](tutorials/migration.md) if you have two tables, [API release review](tutorials/api.md) if you know the affected consumer, or [claim verification](tutorials/research.md) if you have dated sources. [See all seven local examples](README.md#first-run-in-a-terminal).

## When a smaller check is enough

- Two API files and no consumer profile? Use `compare_api_surface` for 0.020 USDC. Choose the 0.05 release review when you can identify a client and need to assess its exposure.
- Need contradictions in supplied records? Start with `detect_claim_conflicts` for 0.010 USDC. Choose the 0.05 claim workflow for a verdict tied to a specific claim, date and question.
- Need one position explained? Use `explain_position_change` for 0.02 USDC. Use the 0.05 portfolio review to attribute changes across holdings.
- If the broader decision is already clear, inspect the workflow first. Separate calls are priced individually and do not credit a later purchase.

Prices above refer to bundled Base offers. Check the actual quote before buying. Never infer that a narrower operation accepts the workflow body unchanged.

## Inspect any catalog sample

Use a local checkout. Run this from the repository root. Change the name to any operation in the [catalog](CATALOG.md). No credentials or calls are required.

```sh
python3 - verify_claim <<'PY'
from pathlib import Path
import json, sys
example = json.loads(Path("axivor-kit/recipes.json").read_text(encoding="utf-8"))[sys.argv[1]]
print(json.dumps(example["body"], indent=2))
print(example["expected"]["markdown"])
PY
```

| Decision | Inspect this example | What to look for |
|---|---|---|
| Can a site ship after a link check? | website_health_audit | Two findings remain even with complete sample coverage. Inspect their sections before releasing. |
| Did the migration preserve the right rows? | reconcile_datasets | Count affected keys separately from violations. Five violations affect three rows. CSV syntax alone cannot establish equality. |
| Will the new API break this integration? | audit_api_release | Trace the blocked ledger client back to its operations. For a structural diff alone start with compare_api_surface. |
| Should the merchant raise prices? | review_product_profitability | Check return costs before interpreting SKU A's EUR 4 shortfall. |
| Did prices drive a portfolio gain? | review_portfolio_change | The USD 70 increase includes a USD 90 quantity effect and a negative USD 20 price effect. |
| Is the fee claim supported? | verify_claim | Show both conflicting records. A partial verdict leaves the dispute open. |

Use [the selection skill](skills/axivor-intelligence/SKILL.md) to identify missing inputs. All results here are synthetic. Buying a live operation is separate and optional.

## Reproduce the migration discrepancy

From the repository root, compare the input with the narrative below. First predict whether the count of violations should equal the count of affected rows. Then inspect the report and identify the EUR 0.01 discrepancy and distinguish dataset-level balance checks from row-level findings.

```sh
python3 - <<'PY'
from pathlib import Path
import json
sample = json.loads(Path("axivor-kit/recipes.json").read_text(encoding="utf-8"))["reconcile_datasets"]
print(json.dumps(sample["body"], indent=2))
print(sample["expected"]["markdown"])
PY
```

For an agent, request the same sample via `axivor_recipe` with `{"operation":"reconcile_datasets"}`. Ask the agent to separate evidence in the response from its suggested next steps. Only use the live service after reviewing the data and price.
