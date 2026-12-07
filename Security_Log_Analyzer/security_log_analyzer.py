import csv
import re
from collections import Counter
from pathlib import Path

LOG_FILE = Path("Security_Log_Analyzer/sample_logs.txt")
REPORT_FILE = Path("Security_Log_Analyzer/reports/security_report.csv")
THRESHOLD = 3


def analyze_logs():
    """Analyze sample authentication logs."""
    failures = Counter()

    if not LOG_FILE.exists():
        print("Log file not found!")
        return

    with LOG_FILE.open("r", encoding="utf-8") as file:
        for line in file:
            match = re.search(
                r"username=(\S+)\s+ip=(\S+)\s+status=(FAILED|SUCCESS)",
                line
            )

            if match:
                username, ip, status = match.groups()

                if status == "FAILED":
                    failures[ip] += 1

    print("\nSECURITY LOG ANALYSIS")
    print("---------------------")

    for ip, count in failures.items():
        if count >= THRESHOLD:
            print(f"ALERT: {ip} had {count} failed attempts")

    with REPORT_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["IP Address", "Failed Attempts", "Status"])

        for ip, count in failures.items():
            status = "ALERT" if count >= THRESHOLD else "Normal"
            writer.writerow([ip, count, status])

    print(f"\nReport saved to: {REPORT_FILE}")


if __name__ == "__main__":
    analyze_logs()
