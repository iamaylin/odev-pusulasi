import json
import time
from pathlib import Path
from analyzer import analyze_assignment

previous = json.loads(
    Path("results/benchmark.json").read_text(encoding="utf-8")
)

results = []

for test in previous:

    if test["technique"] != "Zero-shot":
        continue

    print(f"Test ediliyor: {test['scenario']}", flush=True)

    start = time.perf_counter()

    output = analyze_assignment(
        test["input"],
        "Optimize Edilmiş Prompt V2",
        reference_date="2026-12-18"
    )

    results.append({
        "scenario": test["scenario"],
        "technique": "Optimize Edilmiş Prompt V2",
        "reference_date": "2026-12-18",
        "input": test["input"],
        "output": output,
        "duration_seconds": round(time.perf_counter() - start, 2),
        "status": "success"
    })

Path("results/optimization_v2.json").write_text(
    json.dumps(results, ensure_ascii=False, indent=2),
    encoding="utf-8"
)

print("3 optimizasyon testi tamamlandı.")