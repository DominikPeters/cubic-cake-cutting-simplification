# Original simplicity rubric and pass

These five files are the recovered originals, including the original case inventory in the Python program. They match the original workspace copies byte for byte. Run from the repository root.

```sh
python3 archive/v1/cubic_simplicity.py --test
python3 archive/v1/cubic_simplicity.py archive/v1/cubic-pass30.json
python3 archive/v1/cubic-pass30-checks.py
```

The historical ledger reproduces 53 retirements and 18 additions, giving 35 saved. The numerical checks exercise selected subclaims. The historical interpretation has a [later review](../../proposals/pass30/README.md). Current work is consistently scored against [R1](../../rubric/README.md). See the [inventory comparison](../../proposals/compiler/rubrics.md) before translating points.
