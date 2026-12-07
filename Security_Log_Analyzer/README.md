# Python-Based Security Log Analyzer

## Project Description
This project uses Python to analyze sample authentication logs and
identify repeated failed login attempts.

## Features
- Reads authentication log files.
- Identifies failed login attempts.
- Counts failures by IP address.
- Flags IP addresses with three or more failures.
- Exports results into a CSV report.

## Requirements
- Python 3.10 or newer.
- No external Python packages required.

## How to Run
From the repository root, run:

python Security_Log_Analyzer/security_log_analyzer.py

## Project Files
- security_log_analyzer.py: Main Python program.
- sample_logs.txt: Sample authentication data.
- reports/security_report.csv: Generated analysis report.

## Threshold
Three or more failed login attempts from an IP address
will trigger an alert.

## Disclaimer
This project uses sample data for educational purposes.
It is not a production security monitoring system.
