import csv
import re
from collections import Counter
from pathlib import Path

LOG_FILE = Path("Security_Log_Analyzer/sample_logs.txt")
REPORT_FILE = Path("Security_Log_Analyzer/reports/security_report.csv")
THRESHOLD = 3


def analyze_logs():
    """Analyze authentication logs for repeated failed logins."""
    failures = Counter()
    total_entries = 0
    invalid_entries = 0

    try:
        with LOG_FILE.open("r", encoding="utf-8") as file:
            for line in file:
                total_entries += 1

                match = re.search(
                    r"username=(\S+)\s+ip=(\S+)\s+status=(FAILED|SUCCESS)",
                    line
                )

                if not match:
                    invalid_entries += 1
                    continue

                username, ip, status = match.groups()

                if status == "FAILED":
                    failures[ip] += 1

    except OSError as error:
        print(f"Error reading log file: {error}")
        return

    total_failures = sum(failures.values())
    alerts = sum(count >= THRESHOLD for count in failures.values())

    print("\nSECURITY LOG ANALYSIS")
    print("---------------------")
    print(f"Total log entries: {total_entries}")
    print(f"Failed login attempts: {total_failures}")
    print(f"IP addresses flagged: {alerts}")
    print(f"Invalid entries: {invalid_entries}")

    for ip, count in sorted(failures.items()):
        status = "ALERT" if count >= THRESHOLD else "Normal"
        print(f"{ip}: {count} failed attempts - {status}")

    try:
        with REPORT_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["IP Address", "Failed Attempts", "Status"])

            for ip, count in sorted(failures.items()):
                status = "ALERT" if count >= THRESHOLD else "Normal"
                writer.writerow([ip, count, status])

        print(f"\nReport saved to: {REPORT_FILE}")

    except OSError as error:
        print(f"Error saving report: {error}")


if __name__ == "__main__":
    analyze_logs()
