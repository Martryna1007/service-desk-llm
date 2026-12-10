import json
from time import perf_counter

from triage import ROOT, ModelError, configured_model, triage


def main():
    cases = json.loads((ROOT / "eval_cases.json").read_text(encoding="utf-8-sig"))
    model = configured_model()
    print(f"Model: {model.model}", flush=True)
    success = 0
    for case in cases:
        started = perf_counter()
        try:
            result = triage(case["ticket"], model)
            value = result.get("source", {}).get("id", "REVIEW")
        except ModelError as error:
            value = f"ERROR: {error}"
        correct = value == case["expected"]
        success += correct
        print(f'{case["id"]}: {"PASS" if correct else "FAIL"} | expected={case["expected"]} actual={value} | {perf_counter() - started:.1f}s',
              flush=True)
    print(f"{success}/{len(cases)}", flush=True)
    return 0 if success == len(cases) else 1


if __name__ == "__main__":
    raise SystemExit(main())

