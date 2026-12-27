# Domain 1 – Baseline Assessment & Verification Record

- **Student Name:** SURENDHAR S
- **Register Number:** 7376251CS437
- **Department / Year:** Computer Science and Engineering (CSE) / II Year
- **Domain:** Domain 1 – AI & Data Intelligence
- **Registered Challenge:** NVIDIA AI / Technology Student Programs *(Catalogue Ref: Challenge #3, Organizer: NVIDIA)*
- **Mandatory Week 1 Task:** Create a GitHub repository and record baseline results
- **Verification Timestamp:** 2026-12-27 15:44:40 IST

---

## 1. Day 1 – Personal Knowledge & Logic Baseline Assessment

| Assessment Component | Question Count | Coverage | Status |
|---|---|---|---|
| Python Knowledge | 5 | Floor division, immutability, `len()`, negative indexing, type casting | `PENDING STUDENT ACTION` (Script ready & validated) |
| Logical Reasoning | 5 | Sequences, deductive logic, loop dry-run trace, cipher encoding, compound conditionals | `PENDING STUDENT ACTION` (Script ready & validated) |
| Basic Data Literacy | 5 | CSV format, median calculation, tabular schema, missing values (`NaN`), outlier sensitivity | `PENDING STUDENT ACTION` (Script ready & validated) |
| **Total Diagnostic Bank** | **15** | **Validated via `nvidia_baseline_assessment.py --validate-bank`** | **`15 / 15` Questions Validated; Student Score Pending** |

> **Why Personal Score Is Pending:** An unassisted baseline score must reflect the student's genuine attempt (`SURENDHAR S`). Run the interactive diagnostic script locally to record your real score:
> ```powershell
> python baseline/nvidia_baseline_assessment.py
> ```

---

## 2. Verified Practical & Environment Baseline Results (Executed Locally)

| Check / Benchmark | Tool / Script | Actual Observed Result | Status |
|---|---|---|---|
| Active Python Runtime | `day2_env_verify.py` | Python `2.7.17` (`C:\Python27\python.exe`), `pip 19.2.3` | `INSTALLED (LEGACY 2.7)` |
| Python 3.x Runtime | `python3 --version` | Windows Store alias stub (Python 3 not installed) | `PENDING STUDENT ACTION` |
| Jupyter Notebook | `jupyter --version` | Not installed (`'jupyter' is not recognized`) | `PENDING STUDENT ACTION` |
| Git Version Control | `git --version` | `git version 2.53.0.windows.1` (`user=surendhar-sura`) | `COMPLETED & VERIFIED` |
| IDE Availability | `code --version` | VS Code `1.147.0` (`x64`) | `COMPLETED & VERIFIED` |
| Day 3 Variables & I/O | `day3_variables_io.py --demo` | Verified `str`, `int`, `float`, `bool`, `list`, `/` vs `//` | `COMPLETED & VERIFIED (1/1 PASS)` |
| Day 4 Five Exercises | `run_all_tests.py` | `ex01`–`ex05` executed across edge & normal inputs | `COMPLETED & VERIFIED (16/16 PASS)` |
| Question Bank Integrity | `nvidia_baseline_assessment.py --validate-bank` | Schema & answer-key integrity verified | `COMPLETED & VERIFIED (15/15 VALID)` |

---

## 3. Identified Improvement Areas (Week 1 Baseline Reflection)

1. **Runtime Upgrade Required:** Upgrade from legacy `Python 2.7.17` to `Python 3.12+` and install `jupyter` (`pip install notebook`) before starting Week 2 CSV/Pandas analysis.
2. **Division & Type Safety:** Maintain explicit `from __future__ import division` or Python 3 runtime so `/` performs floating-point division and `//` performs floor division predictably.
3. **Edge-Case Validation:** Continue enforcing negative-number and zero checks (e.g., `N >= 0` in summation, negative parity `n % 2 == 0`, equality ties in `find_largest`).
