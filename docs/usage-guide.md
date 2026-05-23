# Cloud Automation Project Usage Guide

## Project Overview
This project automates AWS EC2 provisioning using Python scripts, Bash scripts, and PowerShell scripts.

---

## Requirements
- Python
- AWS CLI
- Git
- VS Code

---

## Activate Virtual Environment

```bash
source venv/Scripts/activate
```

---

## Configure AWS

```bash
aws configure
```

---

## Run EC2 Automation Script

```bash
python scripts/aws/create_ec2.py
```

---

## Run Bash Cleanup Script

```bash
./scripts/bash/cleanup.sh
```

---

## Run PowerShell Script

```bash
powershell -ExecutionPolicy Bypass -File scripts/powershell/stop_vm.ps1
```

---

## Check Logs

```bash
cat logs/automation.log
```

---

## Output File

```bash
cat outputs/result.txt
```