import json

counts = {"ERROR": 0, "WARNING": 0, "INFO": 0, "CRITICAL": 0, "DEBUG": 0}

with open("sample.log") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        for level in counts:
            if level in line:
                counts[level] += 1

for level, total in counts.items():
    print(f"{level}: {total}")

with open("summary.json", "w") as out:
    json.dump(counts, out, indent=2)
