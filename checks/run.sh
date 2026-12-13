#!/bin/sh
# Run the R1 comparisons and local checks from the repository root.
set -eu
cd "$(dirname "$0")/.."
export PYTHONDONTWRITEBYTECODE=1
python3 -c 'import sys; sys.exit(0 if __debug__ else "Enable Python assertions before running checks")'

python3 -m unittest discover -s tests -v
python3 checks/check_simplifications.py

python3 rubric/score.py
python3 rubric/score.py proposals/pass30/change.json
python3 rubric/score.py proposals/pass30/change.json --overlay proposals/pass30/review.json
python3 proposals/two-child/compare.py
python3 rubric/score.py proposals/compiler/change.json --require-coverage
python3 proposals/physical/ledger.py
python3 rubric/score.py proposals/physical/physical.json --require-coverage
python3 rubric/score.py proposals/physical/change.json --overlay proposals/physical/placement.json --require-coverage
python3 rubric/score.py proposals/physical/physical.json --overlay proposals/parallel/change.json --require-coverage
python3 rubric/score.py proposals/physical/physical.json --overlay proposals/finish/change.json --require-coverage
python3 proposals/direct-support/ledger.py
python3 rubric/score.py proposals/direct-support/change.json --require-coverage
python3 rubric/score.py proposals/direct-support/change.json --overlay proposals/direct-support/strict.json
python3 proposals/unify/compare.py
python3 proposals/credits/compare.py

for check in proposals/*/check*.py proposals/*/check*.mjs; do
    echo "Running $check"
    case "$check" in
        *.py) python3 "$check" ;;
        *.mjs) node "$check" ;;
    esac
done
