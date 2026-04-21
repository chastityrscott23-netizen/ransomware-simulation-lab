# Scenario: Mock Ransomware Incident

## Overview
A user reports that shared business files are suddenly inaccessible. Several documents now have a new `.locked` extension, and a ransom note appears in the working directory.

## Objective
The security team must:
1. Identify what changed
2. Confirm scope
3. Preserve logs
4. Restore from known-good state
5. Document lessons learned

## Inject ideas
- Help desk ticket: “I can’t open the finance files.”
- SOC alert: “Mass file rename activity detected.”
- Leadership asks: “Was customer data affected?”
- Backup team asks: “Do you want us to start restore validation?”

## Expected analyst actions
- Validate impacted host and directory
- Review timestamps and log entries
- Identify the first changed files
- Compare pre/post file states
- Restore normal file names
- Write a short incident summary
