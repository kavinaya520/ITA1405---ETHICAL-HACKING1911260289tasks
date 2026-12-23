# Task 01 – Vulnerability Identification

Task folder for SIMATS Engineering, ITA14 Ethical Hacking, Assignment 1 (CO1), Task 1.\n\n**Student:** Kavinaya A  \n**Register number:** 1911260289

## Important scope and safety
- Use only an isolated lab that you own and are authorized to test.
- Do not scan SentryCare, a hospital network, public IPs, campus networks, or any third-party system.
- No exploitation, denial-of-service, password attacks, data extraction, or configuration changes.
- The script below is limited to private IPv4 ranges and uses conservative Nmap service-inventory options. It does not run exploit or vulnerability scripts.
- Replace all placeholders in `docs/ROE.md` and obtain the required authorization before running anything.

## Repository structure
- `docs/ROE.md` – editable Rules of Engagement template.
- `docs/manual_checklist.md` – manual and checklist-based review sheet.
- `data/ground_truth_template.csv` – record lab weaknesses you intentionally seed.
- `scripts/safe_inventory.py` – private-range-only Nmap inventory helper.
- `results/README.md` – where to store raw outputs and measured findings.
- `report/` – place final, verified vulnerability assessment report here.

## Requirements
1. Kali Linux or another lab VM with Python 3.
2. Nmap installed.
3. A private, isolated lab subnet and written RoE.

## Run
From the repository directory:
```bash
python3 scripts/safe_inventory.py --scope 192.168.56.0/24 --out results
```
Change the example subnet to the exact private subnet in your RoE. The script asks for confirmation and rejects non-private ranges. It creates a text and XML Nmap inventory output.

## Do not overstate results
The example comparison figures in the assignment answer document are illustrative only. Record actual observations and raw output from your own lab. A scanner finding is not confirmed until reviewed.
