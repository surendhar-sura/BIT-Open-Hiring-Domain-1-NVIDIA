# BIT-Open-Hiring-Domain-1-NVIDIA

Week 1 repository for **BIT Open Hiring Challenges** (**Domain 1 – AI & Data Intelligence**).

- **Student Name:** SURENDHAR S  
- **Register Number:** 7376251CS437  
- **Department / Year:** Computer Science and Engineering (CSE) / II Year  
- **Institution:** Bannari Amman Institute of Technology (BIT), Sathyamangalam  
- **Registered Challenge:** NVIDIA AI / Technology Student Programs *(Organizer: NVIDIA | Catalogue Ref: Challenge #3)*  
- **Mandatory Week 1 Task:** Create a GitHub repository and record baseline results  

---

## Repository Structure

```text
DOMAIN_1_NVIDIA/
├── baseline/
│   ├── nvidia_baseline_assessment.py   # 15-question Python, Logic & Data Literacy diagnostic
│   ├── nvidia_baseline_record.md       # Baseline assessment & verification record
│   └── nvidia_baseline_record.json     # Structured machine-readable baseline summary
├── source_code/
│   ├── day2_env_verify.py              # Local Python / Jupyter / Git / VS Code probe
│   ├── day3_variables_io.py            # Variables, data types, casting & I/O practice
│   ├── ex01_even_odd_classifier.py     # Exercise 1: Even / Odd classifier
│   ├── ex02_number_sign_analyzer.py    # Exercise 2: Positive / Negative / Zero analyzer
│   ├── ex03_largest_of_three.py        # Exercise 3: Largest of three integers
│   ├── ex04_multiplication_table.py    # Exercise 4: Loop multiplication table
│   ├── ex05_sum_1_to_n.py              # Exercise 5: Sum 1 to N with validation
│   └── run_all_tests.py                # Automated subprocess test suite (16 cases)
├── evidence/                           # Raw terminal logs & captured PNG screenshots
├── report/
│   └── Domain_1_NVIDIA_Week_1_Report.pdf
└── README.md
```

---

## Verified Environment & Test Status (27-12-2026)

| Item | Status | Observed Verification |
|---|---|---|
| Python Runtime | Installed (Legacy) | `Python 2.7.17` (`C:\Python27\python.exe`), `pip 19.2.3` |
| Python 3.x | **PENDING STUDENT ACTION** | `python3` resolves only to Windows Store alias |
| Jupyter Notebook | **PENDING STUDENT ACTION** | `jupyter` command not installed yet |
| Git CLI | Verified | `git version 2.53.0.windows.1` (`user.name = surendhar-sura`) |
| VS Code IDE | Verified | `1.147.0` (`x64`) |
| Day 3 & Day 4 Python Suite | Verified (`16/16 PASS`) | All 16 test cases executed cleanly via `run_all_tests.py` |
| Day 1 Personal MCQ Attempt | **COMPLETED (`15/15`, `100%`)** | Recorded via Chrome Assessment Portal (`2026-12-27 16:44:34`, duration `02:39`) in `baseline/nvidia_personal_attempt.json` |
| GitHub Remote Push | **PUBLISHED & VERIFIED** | Pushed to `https://github.com/surendhar-sura/BIT-Open-Hiring-Domain-1-NVIDIA` (`main`) |

---

## How to Run Locally

```powershell
# 1. Verify local development environment
python source_code/day2_env_verify.py

# 2. Run Day 3 variables & I/O demonstration
python source_code/day3_variables_io.py --demo

# 3. Execute automated test suite (Day 3 + 5 exercises)
python source_code/run_all_tests.py

# 4. Validate & take the Day 1 baseline diagnostic quiz
python baseline/nvidia_baseline_assessment.py --validate-bank
python baseline/nvidia_baseline_assessment.py
```

## GitHub Repository URL

- `https://github.com/surendhar-sura/BIT-Open-Hiring-Domain-1-NVIDIA` (`main` branch pushed & verified)
