# Name: Nupur Sharma
# Roll Number: RU-25-10923
# Unit: 4
# Question Number: 4.1

from collections import Counter
from datetime import datetime
from pathlib import Path
import re

folder = Path(__file__).resolve().parent
log_file = folder / "server.log"
report_file = folder / "report.txt"
audit_file = folder / "audit.txt"

sample_logs = [
    "2026-12-18 09:00:00 INFO Server started successfully",
    "2026-12-18 09:02:00 INFO User login completed",
    "2026-12-18 09:04:00 WARNING Memory usage is high",
    "2026-12-18 09:06:00 ERROR Database connection failed",
    "2026-12-18 09:08:00 INFO Database connection restored",
    "2026-12-18 09:10:00 INFO User requested dashboard",
    "2026-12-18 09:12:00 WARNING Response time is slow",
    "2026-12-18 09:14:00 INFO Cache refreshed",
    "2026-12-18 09:16:00 ERROR File not found",
    "2026-12-18 09:18:00 INFO File upload completed",
    "2026-12-18 09:20:00 INFO User logout completed",
    "2026-12-18 09:22:00 WARNING Disk space is low",
    "2026-12-18 09:24:00 INFO Backup started",
    "2026-12-18 09:26:00 INFO Backup completed",
    "2026-12-18 09:28:00 ERROR Network timeout occurred",
    "2026-12-18 09:30:00 INFO Network connection restored",
    "2026-12-18 09:32:00 INFO Server health check passed",
    "2026-12-18 09:34:00 WARNING CPU usage is high",
    "2026-12-18 09:36:00 INFO Report generated successfully",
    "2026-12-18 09:38:00 INFO Server running normally"
]

# Write sample server log using write mode.
with open(log_file, "w", encoding="utf-8") as file:
    file.write("\n".join(sample_logs) + "\n")

with open(log_file, "r", encoding="utf-8") as file:
    lines = file.readlines()

severity = {"INFO": 0, "WARNING": 0, "ERROR": 0}
all_words = []
for line in lines:
    for level in severity:
        if re.search(r"\b" + level + r"\b", line):
            severity[level] += 1
    all_words.extend(re.findall(r"\b[a-zA-Z]+\b", line.lower()))

report = [
    "SERVER LOG ANALYSIS REPORT",
    "=" * 30,
    f"Total lines: {len(lines)}",
    f"Total words: {len(all_words)}",
    f"Total characters: {sum(len(line) for line in lines)}",
    "",
    "Severity counts:"
]
for level, count in severity.items():
    report.append(f"{level}: {count}")
report += ["", "Top 5 frequent words:"]
for word, count in Counter(all_words).most_common(5):
    report.append(f"{word}: {count}")

with open(report_file, "w", encoding="utf-8") as file:
    file.write("\n".join(report))

# Append execution timestamp using append mode.
with open(audit_file, "a", encoding="utf-8") as file:
    file.write("Executed at: " + datetime.now().isoformat(timespec="seconds") + "\n")

print("\n".join(report))
print("\nSaved report.txt and updated audit.txt.")
