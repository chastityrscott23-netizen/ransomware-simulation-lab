# Ransomware Simulation Lab

A safe, portfolio-ready cybersecurity project that **simulates the impact of a ransomware incident without using malware or encryption**.

This project is designed for:
- cybersecurity students
- SOC / IR practice
- tabletop exercises
- GitHub portfolio projects

## What this project does

This lab simulates a ransomware-style incident by:
- creating dummy business files
- renaming files to imitate impact
- dropping a mock ransom note
- generating incident logs
- restoring the files back to normal

It **does not encrypt files, spread across a network, evade defenses, or provide offensive ransomware capability**.

---

## Skills demonstrated

- Incident response fundamentals
- Safe malware-impact simulation
- Python scripting
- Logging and audit trail creation
- Cybersecurity lab design
- Documentation for GitHub portfolios

---

## Project structure

```text
ransomware-simulation-lab/
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── docs/
│   ├── scenario.md
│   ├── incident_response_checklist.md
│   └── resume-bullets.md
├── sample_data/
│   └── placeholder.txt
├── src/
│   ├── create_lab_files.py
│   ├── simulate_attack.py
│   ├── restore_files.py
│   └── utils.py
└── screenshots/
```

---

## Features

### 1. Create test files
Generates fake office documents in a local lab folder.

### 2. Simulate ransomware impact safely
Renames files with a mock extension and writes a ransom note.

### 3. Produce audit logs
Creates a timestamped log of actions for review.

### 4. Restore the lab
Restores files to their original names using a manifest.

---

## How to run

### Prerequisites
- Python 3.10+

### Setup
```bash
git clone https://github.com/yourusername/ransomware-simulation-lab.git
cd ransomware-simulation-lab
python -m venv venv
```

Activate the virtual environment:

**Windows PowerShell**
```powershell
venv\Scripts\Activate.ps1
```

**macOS/Linux**
```bash
source venv/bin/activate
```

Install dependencies:
```bash
pip install -r requirements.txt
```

---

## Usage

### Step 1: Create a safe lab dataset
```bash
python src/create_lab_files.py
```

### Step 2: Run the simulation
```bash
python src/simulate_attack.py
```

### Step 3: Restore the files
```bash
python src/restore_files.py
```

---

## Example output

### Before simulation
```text
lab_environment/
├── Finance_Q1_Report.txt
├── HR_Payroll_Summary.txt
├── Operations_Vendor_List.txt
```

### After simulation
```text
lab_environment/
├── Finance_Q1_Report.txt.locked
├── HR_Payroll_Summary.txt.locked
├── Operations_Vendor_List.txt.locked
├── README_RESTORE_FILES.txt
├── attack_manifest.json
└── ransomware_simulation.log
```

### After restore
```text
lab_environment/
├── Finance_Q1_Report.txt
├── HR_Payroll_Summary.txt
├── Operations_Vendor_List.txt
├── README_RESTORE_FILES.txt
├── attack_manifest.json
└── ransomware_simulation.log
```

---

## Safe-use notice

This project is for **defensive security education only**. It intentionally avoids:
- encryption
- persistence
- credential theft
- lateral movement
- payload delivery
- privilege escalation
- destructive actions

---

## Portfolio summary

Built a safe Python-based ransomware simulation lab to practice incident response. The project creates mock business files, simulates file-impact behavior by renaming them with a placeholder extension, drops a training ransom note, logs all actions, and restores the files using a manifest-based recovery process.

---

## Suggested GitHub topics

`cybersecurity` `python` `incident-response` `soc` `blue-team` `security-lab` `ransomware-simulation`

---

## Future improvements

- Add a SIEM-style alert generator
- Add CSV timeline export
- Add unit tests
- Add Docker support for consistent lab setup
- Add a small Flask dashboard for simulation metrics

---

## Disclaimer

This repository is intended only for legal, authorized, defensive security training in isolated environments.
