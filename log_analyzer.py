error = 0

with open("sample.log") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        if "ERROR" in line:
            error += 1

print(f"ERROR: {error}")
