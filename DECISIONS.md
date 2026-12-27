# Which check answers the question?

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
