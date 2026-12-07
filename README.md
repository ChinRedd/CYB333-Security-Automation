CYB333 Security Automation

Python security automation coursework and projects for National University.

Project Overview

This repository contains my work for CYB333 Security Automation. The goal is to develop practical Python skills and learn how automation can support cybersecurity tasks.

My main project is a Python Security Log Analyzer. It reads sample authentication logs, identifies failed login attempts, counts failures by IP address, flags repeated attempts, and generates a CSV report.

Main Project: Security Log Analyzer

Features

- Reads authentication log entries from a text file.
- Identifies successful and failed login attempts.
- Counts failed attempts by IP address.
- Flags IP addresses with three or more failed attempts.
- Identifies invalid log entries.
- Displays a summary of the analysis.
- Exports results to a CSV report.
- Includes basic file error handling.

Project Structure

- "Security_Log_Analyzer/" – Main security log analyzer project.
  - "security_log_analyzer.py" – Python program.
  - "sample_logs.txt" – Sample authentication logs.
  - "reports/" – Generated CSV reports.
  - "README.md" – Project-specific documentation.
- "Midterm/" – Midterm Python exercises and scripts.
- "Screenshots/" – Project screenshots and AI assistance evidence.
- "Jupyter_Test.ipynb" – Python and Jupyter environment testing.

Requirements

- Python 3.10 or newer.
- GitHub Codespaces or another Python development environment.
- No external Python packages are required for the Security Log Analyzer.

How to Run the Security Log Analyzer

1. Open the repository in GitHub Codespaces.

2. Open the terminal.

3. Run:
   
   "python Security_Log_Analyzer/security_log_analyzer.py"

4. Review the analysis displayed in the terminal.

5. Open "Security_Log_Analyzer/reports/security_report.csv" to view the generated report.

Testing

The sample log file contains seven entries. During testing, the analyzer reported:

- Total log entries: 7
- Failed login attempts: 6
- IP addresses flagged: 1
- Invalid entries: 0

The program successfully generated a CSV report.

AI Tools

I used ChatGPT and GitHub Copilot Chat as learning and development resources. They helped explain Python concepts, review code, identify possible improvements, and support troubleshooting.

AI suggestions were reviewed as part of the learning process rather than automatically applied.

Project Purpose

This project demonstrates my developing skills in Python programming, security log analysis, automation, file handling, error handling, and GitHub version control.

The sample logs are for educational testing and do not represent actual security incidents.