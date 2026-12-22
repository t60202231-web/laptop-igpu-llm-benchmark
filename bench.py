import csv, json, subprocess, sys

MODEL = sys.argv[1]
CONFIGS = {
    "cpu": ["-dev", "none", "-t", "2,4,8,10"],
    "vulkan": ["-dev", "Vulkan0", "-ngl", "99"],
    "hybrid": ["-dev", "Vulkan0", "-ngl", "0", "-t", "4,8"],
}

rows = []
for name, extra in CONFIGS.items():
    print(f"Running {name}...")
    command = ["./llama-bench", "-m", MODEL, "-p", "512", "-n", "128",
               "-r", "3", "-o", "json", *extra]
    result = subprocess.run(command, stdout=subprocess.PIPE, text=True, check=True)
    for r in json.loads(result.stdout):
        rows.append({
            "backend": name,
            "threads": r["n_threads"],
            "test": "prompt reading" if r["n_prompt"] else "reply writing",
            "tokens_per_sec": round(r["avg_ts"], 1),
            "variation": round(r["stddev_ts"], 1),
        })

with open("results.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

for test in ["reply writing", "prompt reading"]:
    best = max((r for r in rows if r["test"] == test),
               key=lambda r: r["tokens_per_sec"])
    print(f"Fastest {test}: {best['backend']}, {best['threads']} threads, "
          f"{best['tokens_per_sec']} tokens/s")