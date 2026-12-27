"""Day 1: Domain 1 Baseline Assessment (NVIDIA AI / Technology Student Programs).

Covers Python Knowledge (5), Logical Reasoning (5), and Basic Data Literacy (5).
Modes:
  --validate-bank : Verify question schema integrity (does not fabricate student score)
  --show-questions: Print all 15 baseline questions without answers
  (default)       : Run interactive quiz for SURENDHAR S and record real attempt JSON
"""

from __future__ import print_function

import datetime
import json
import os
import sys


QUESTION_BANK = [
    # Category 1: Python Knowledge (5)
    {
        "id": "NV-PY-01",
        "category": "Python Knowledge",
        "prompt": "What is the output of: x = 7 // 2; print(x) in Python 3?",
        "options": ["3.5", "3", "4", "TypeError"],
        "answer": 1,
        "explanation": "Floor division (//) truncates downward to an integer quotient (3).",
    },
    {
        "id": "NV-PY-02",
        "category": "Python Knowledge",
        "prompt": "Which built-in Python collection type is immutable after creation?",
        "options": ["list", "dict", "tuple", "set"],
        "answer": 2,
        "explanation": "A tuple is immutable; lists, dicts, and sets allow in-place mutation.",
    },
    {
        "id": "NV-PY-03",
        "category": "Python Knowledge",
        "prompt": "What does len('NVIDIA_AI') evaluate to?",
        "options": ["8", "9", "10", "7"],
        "answer": 1,
        "explanation": "'NVIDIA_AI' contains 9 characters including the underscore.",
    },
    {
        "id": "NV-PY-04",
        "category": "Python Knowledge",
        "prompt": "Given scores = [10, 20, 30, 40], what is scores[-2]?",
        "options": ["20", "30", "40", "IndexError"],
        "answer": 1,
        "explanation": "Negative index -1 is 40 and -2 is 30.",
    },
    {
        "id": "NV-PY-05",
        "category": "Python Knowledge",
        "prompt": "What is the type of int('25') in Python?",
        "options": ["str", "float", "int", "bool"],
        "answer": 2,
        "explanation": "int('25') parses the numeric string and returns an integer (int).",
    },
    # Category 2: Logical Reasoning (5)
    {
        "id": "NV-LG-01",
        "category": "Logical Reasoning",
        "prompt": "Find the next number in the sequence: 3, 6, 12, 24, ___",
        "options": ["36", "42", "48", "50"],
        "answer": 2,
        "explanation": "Each term doubles the previous value: 24 * 2 = 48.",
    },
    {
        "id": "NV-LG-02",
        "category": "Logical Reasoning",
        "prompt": "All GPUs in Lab 1 support CUDA. Node G4 is in Lab 1. Which must be true?",
        "options": [
            "Only Lab 1 has GPUs",
            "Node G4 supports CUDA",
            "Node G4 runs Linux",
            "Lab 1 has 4 nodes",
        ],
        "answer": 1,
        "explanation": "By universal instantiation, Node G4 inherits Lab 1's property.",
    },
    {
        "id": "NV-LG-03",
        "category": "Logical Reasoning",
        "prompt": "Trace: total = 0; for i in [1,2,3,4]: if i % 2 == 0: total += i. Final total?",
        "options": ["4", "6", "10", "2"],
        "answer": 1,
        "explanation": "Even terms 2 and 4 are accumulated: 2 + 4 = 6.",
    },
    {
        "id": "NV-LG-04",
        "category": "Logical Reasoning",
        "prompt": "If CODE shifts +1 per letter to DPEF, how is DATA encoded?",
        "options": ["EBUB", "CZSZ", "EBUA", "DBUB"],
        "answer": 0,
        "explanation": "D->E, A->B, T->U, A->B yields EBUB.",
    },
    {
        "id": "NV-LG-05",
        "category": "Logical Reasoning",
        "prompt": "Which Boolean condition is True when age is between 18 and 25 inclusive?",
        "options": [
            "age > 18 and age < 25",
            "age >= 18 or age <= 25",
            "age >= 18 and age <= 25",
            "age == 18 and age == 25",
        ],
        "answer": 2,
        "explanation": "Inclusive bounds require >= 18 AND <= 25.",
    },
    # Category 3: Basic Data Literacy (5)
    {
        "id": "NV-DL-01",
        "category": "Basic Data Literacy",
        "prompt": "Which file format stores tabular data using delimiter-separated plain text rows?",
        "options": ["PNG", "CSV", "MP3", "EXE"],
        "answer": 1,
        "explanation": "CSV (Comma-Separated Values) stores structured tabular rows in text.",
    },
    {
        "id": "NV-DL-02",
        "category": "Basic Data Literacy",
        "prompt": "What is the median of the dataset [4, 8, 15, 16, 42]?",
        "options": ["8", "15", "16", "17"],
        "answer": 1,
        "explanation": "In a sorted list of 5 items, the 3rd value (15) is the median.",
    },
    {
        "id": "NV-DL-03",
        "category": "Basic Data Literacy",
        "prompt": "In a dataset table, what does each column typically represent?",
        "options": ["An individual observation", "A feature or attribute", "A file backup", "An error code"],
        "answer": 1,
        "explanation": "Rows represent observations/records; columns represent attributes/features.",
    },
    {
        "id": "NV-DL-04",
        "category": "Basic Data Literacy",
        "prompt": "Why do we inspect missing (NaN/null) values before training an AI model?",
        "options": [
            "Null values improve chart colors",
            "Missing values can bias statistics or cause runtime failures",
            "Null values automatically speed up execution",
            "They double storage compression",
        ],
        "answer": 1,
        "explanation": "Unhandled missing values distort aggregations and break ML pipelines.",
    },
    {
        "id": "NV-DL-05",
        "category": "Basic Data Literacy",
        "prompt": "Which summary metric is most sensitive to an extreme outlier?",
        "options": ["Median", "Mode", "Arithmetic Mean", "Count"],
        "answer": 2,
        "explanation": "Arithmetic mean sums every observation, so extreme outliers skew it strongly.",
    },
]


def validate_bank():
    """Verify all 15 questions have unique IDs, 4 options, and valid answer indexes."""
    categories = {}
    seen_ids = set()
    for q in QUESTION_BANK:
        assert q["id"] not in seen_ids, "Duplicate ID: " + q["id"]
        seen_ids.add(q["id"])
        assert len(q["options"]) == 4, "Expected 4 options for " + q["id"]
        assert 0 <= q["answer"] < 4, "Invalid answer index for " + q["id"]
        categories[q["category"]] = categories.get(q["category"], 0) + 1
    print("Bank validation PASSED:", len(QUESTION_BANK), "questions ->", categories)


def show_questions():
    """Display all 15 questions cleanly for offline study or review."""
    for idx, q in enumerate(QUESTION_BANK, 1):
        print("\nQ{0}. [{1}] ({2}) {3}".format(idx, q["category"], q["id"], q["prompt"]))
        for opt_i, opt in enumerate(q["options"]):
            print("   {0}) {1}".format(chr(65 + opt_i), opt))


def run_interactive():
    """Run live interactive assessment for student and write genuine attempt JSON."""
    reader = raw_input if sys.version_info[0] < 3 else input
    print("=== NVIDIA CHALLENGE - DAY 1 BASELINE ASSESSMENT (15 QUESTIONS) ===")
    print("Student: SURENDHAR S | Register No: 7376251CS437")
    cat_scores = {}
    cat_totals = {}
    responses = []
    total_correct = 0

    for idx, q in enumerate(QUESTION_BANK, 1):
        cat = q["category"]
        cat_totals[cat] = cat_totals.get(cat, 0) + 1
        print("\nQ{0}/15 [{1}]: {2}".format(idx, cat, q["prompt"]))
        for opt_i, opt in enumerate(q["options"]):
            print("  {0}. {1}".format(opt_i + 1, opt))
        while True:
            ans_raw = reader("Your choice (1-4): ").strip()
            if ans_raw in ("1", "2", "3", "4"):
                choice = int(ans_raw) - 1
                break
            print("Please enter 1, 2, 3, or 4.")
        is_right = choice == q["answer"]
        if is_right:
            total_correct += 1
            cat_scores[cat] = cat_scores.get(cat, 0) + 1
        else:
            cat_scores[cat] = cat_scores.get(cat, 0)
        responses.append({
            "id": q["id"],
            "category": cat,
            "selected_index": choice,
            "correct_index": q["answer"],
            "is_correct": is_right,
        })

    pct = round((total_correct * 100.0) / len(QUESTION_BANK), 2)
    payload = {
        "student_name": "SURENDHAR S",
        "register_number": "7376251CS437",
        "challenge": "NVIDIA AI / Technology Student Programs",
        "domain": "Domain 1 - AI & Data Intelligence",
        "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "score": total_correct,
        "total": len(QUESTION_BANK),
        "percentage": pct,
        "category_breakdown": {
            k: {"correct": cat_scores.get(k, 0), "total": cat_totals[k]}
            for k in cat_totals
        },
        "responses": responses,
    }
    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "nvidia_personal_attempt.json")
    with open(out_path, "w") as f:
        json.dump(payload, f, indent=2)
    print("\n=== RESULT RECORDED ===")
    print("Score: {0}/{1} ({2}%)".format(total_correct, len(QUESTION_BANK), pct))
    print("Saved genuine attempt record to:", out_path)


if __name__ == "__main__":
    if "--validate-bank" in sys.argv:
        validate_bank()
    elif "--show-questions" in sys.argv:
        show_questions()
    else:
        run_interactive()
