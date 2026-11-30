# codeql-dependabot-lab

A small, fictional Python service used only to test two things:

1. Running CodeQL in a CI build and sending the SARIF report to CloudBees Unify with `registerSecurityScan`.
2. What GitHub Dependabot reports for outdated dependencies.

The code in `app.py` contains deliberate security flaws, and `requirements.txt` pins old library versions on purpose.
Do not use any of it in a real project.
