# Name: Rohit Kumar Gope
# Roll No: Erp-RU-25-11202
# Unit: 4
# Question: 4.1

import random
from collections import Counter
from datetime import datetime

LEVELS = ("INFO", "WARNING", "ERROR")
MESSAGES = ["User login successful", "Database connection slow", "Disk space low",
            "Request timeout occurred", "File uploaded successfully", "Cache cleared",
            "Payment failed for order", "Service restarted", "Invalid token received",
            "Backup completed successfully"]


def generate_log(path, n=25):
    random.seed(7)
    with open(path, "w") as f:  # write mode
        for i in range(n):
            ts = f"2026-12-20 10:{i:02d}:{random.randint(0, 59):02d}"
            f.write(f"{ts} {random.choice(LEVELS)} {random.choice(MESSAGES)}\n")


def analyze(path):
    lines = words = chars = 0
    levels = Counter()
    word_counter = Counter()
    with open(path, "r") as f:  # read mode
        for line in f:
            lines += 1
            chars += len(line)
            parts = line.split()
            words += len(parts)
            levels[parts[2]] += 1
            word_counter.update(w.lower() for w in parts[3:])
    return lines, words, chars, levels, word_counter.most_common(5)


def main():
    generate_log("server.log")
    lines, words, chars, levels, top5 = analyze("server.log")
    with open("report.txt", "w") as f:
        f.write("SERVER LOG REPORT\n" + "=" * 30 + "\n")
        f.write(f"Total lines     : {lines}\nTotal words     : {words}\nTotal characters: {chars}\n\n")
        f.write("Severity counts:\n")
        for lv in LEVELS:
            f.write(f"  {lv:<8}: {levels[lv]}\n")
        f.write("\nTop 5 frequent words:\n")
        for w, c in top5:
            f.write(f"  {w:<12}{c}\n")
    with open("audit.txt", "a") as f:  # append mode
        f.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")
    print(open("report.txt").read())
    print("Files created: server.log, report.txt, audit.txt")


if __name__ == "__main__":
    main()
