import json
from pathlib import Path
import requests

BASE_DIR = Path(__file__).resolve().parent.parent
CASES_FILE = BASE_DIR / "evals" / "cases.json"
cases = json.loads(CASES_FILE.read_text(encoding="utf-8"))

passed = 0
for idx, case in enumerate(cases, start=1):
    try:
        res = requests.post("http://127.0.0.1:8000/triage", json={"text": case["input"]})
        if res.status_code == 200:
            data = res.json()
            if data.get("category") == case["expected_category"]:
                passed += 1
                print(f"Case {idx}: PASSED")
            else:
                print(f"Case {idx}: MISMATCH (Expected {case['expected_category']}, got {data.get('category')})")
        else:
            print(f"Case {idx}: HTTP {res.status_code} - {res.text}")
    except Exception as e:
        print(f"Case {idx}: FAILED with exception {str(e)}")

print(f"\nEval Results: {passed}/{len(cases)} matched expected outputs.")