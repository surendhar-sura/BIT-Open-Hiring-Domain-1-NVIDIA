"""Automated test suite for Domain 1 (NVIDIA) Week 1 Python exercises.

Executes Day 3 variables/IO and all 5 conditional/loop scripts as separate
subprocesses, verifies expected stdout and exit codes, and writes genuine test
results to ../evidence/.
"""

from __future__ import print_function

import datetime
import json
import os
import subprocess
import sys


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EVIDENCE_DIR = os.path.join(os.path.dirname(BASE_DIR), "evidence")


def run_case(script, args, expected_substring, expect_rc=0):
    """Run script with CLI args and verify exit code and output substring."""
    path = os.path.join(BASE_DIR, script)
    cmd = [sys.executable, path] + args
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    out, err = proc.communicate()
    stdout_txt = out.decode("utf-8", "replace").strip()
    stderr_txt = err.decode("utf-8", "replace").strip()
    passed = (proc.returncode == expect_rc) and (expected_substring in stdout_txt)
    return {
        "script": script,
        "args": args,
        "expected": expected_substring,
        "exit_code": proc.returncode,
        "stdout": stdout_txt,
        "stderr": stderr_txt,
        "passed": passed,
    }


def main():
    test_matrix = [
        # Day 3 script
        ("day3_variables_io.py", ["--demo"], "Completion %: 100.0", 0),
        # Ex 1: Even/Odd
        ("ex01_even_odd_classifier.py", ["42"], "42 is Even", 0),
        ("ex01_even_odd_classifier.py", ["-7"], "-7 is Odd", 0),
        ("ex01_even_odd_classifier.py", ["0"], "0 is Even", 0),
        # Ex 2: Sign Analyzer
        ("ex02_number_sign_analyzer.py", ["19"], "19 is Positive", 0),
        ("ex02_number_sign_analyzer.py", ["-4.5"], "-4.5 is Negative", 0),
        ("ex02_number_sign_analyzer.py", ["0"], "0 is Zero", 0),
        # Ex 3: Largest of Three
        ("ex03_largest_of_three.py", ["12", "45", "30"], "is 45", 0),
        ("ex03_largest_of_three.py", ["-10", "-3", "-25"], "is -3", 0),
        ("ex03_largest_of_three.py", ["8", "8", "5"], "is 8", 0),
        # Ex 4: Multiplication Table
        ("ex04_multiplication_table.py", ["7", "5"], "7 x 5 = 35", 0),
        ("ex04_multiplication_table.py", ["12", "10"], "12 x 10 = 120", 0),
        # Ex 5: Sum 1 to N
        ("ex05_sum_1_to_n.py", ["10"], "Sum 1 to 10 = 55", 0),
        ("ex05_sum_1_to_n.py", ["0"], "Sum 1 to 0 = 0", 0),
        ("ex05_sum_1_to_n.py", ["100"], "Sum 1 to 100 = 5050", 0),
        ("ex05_sum_1_to_n.py", ["-5"], "Validation Error:", 1),
    ]

    results = []
    passed_count = 0
    print("=== DOMAIN 1 (NVIDIA) - AUTOMATED PYTHON TEST EXECUTION ===")
    print("Python Runtime:", sys.version.split()[0], "| Timestamp:", datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("-" * 68)

    for script, args, expected, rc in test_matrix:
        res = run_case(script, args, expected, rc)
        results.append(res)
        if res["passed"]:
            passed_count += 1
        tag = "PASS" if res["passed"] else "FAIL"
        first_line = res["stdout"].splitlines()[0] if res["stdout"] else "(no stdout)"
        print("[{0}] {1} {2} -> {3}".format(tag, script, " ".join(args), first_line))

    summary = {
        "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "python_version": sys.version.split()[0],
        "total_cases": len(results),
        "passed_cases": passed_count,
        "failed_cases": len(results) - passed_count,
        "cases": results,
    }
    print("-" * 68)
    print("SUMMARY: {0}/{1} test cases PASSED".format(passed_count, len(results)))

    if os.path.isdir(EVIDENCE_DIR):
        with open(os.path.join(EVIDENCE_DIR, "exercises_test_results.json"), "w") as f:
            json.dump(summary, f, indent=2)

    if passed_count != len(results):
        sys.exit(1)


if __name__ == "__main__":
    main()
