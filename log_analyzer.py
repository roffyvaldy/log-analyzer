import argparse
import json

parser = argparse.ArgumentParser(description="Hitung jumlah tiap level di file log")
parser.add_argument("logfile", help="path file log yang dianalisa")
parser.add_argument("--json", dest="json_out", help="simpan hasil ke file JSON ini")
args = parser.parse_args()

counts = {"ERROR": 0, "WARNING": 0, "INFO": 0, "CRITICAL": 0, "DEBUG": 0}

with open(args.logfile) as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        for level in counts:
            if level in line:
                counts[level] += 1

for level, total in counts.items():
    print(f"{level}: {total}")

if args.json_out:
    with open(args.json_out, "w") as out:
        json.dump(counts, out, indent=2)
