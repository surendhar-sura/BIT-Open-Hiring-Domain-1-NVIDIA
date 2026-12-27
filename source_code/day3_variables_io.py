"""Day 3: Python variables, data types, type casting, and I/O practice.

Compatible with both Python 2.7.17 (currently installed) and Python 3.x.
Run with --demo for deterministic non-interactive verification, or without flags
for interactive student input.
"""

from __future__ import print_function, division

import sys


def get_input(prompt):
    """Read a line cleanly on Python 2 or Python 3."""
    try:
        return raw_input(prompt)
    except NameError:
        return input(prompt)


def analyze_student_metrics(student_name, problems_solved, hours_practiced, python3_ready):
    """Demonstrate primitive & collection types, casting, and arithmetic."""
    score_ratio = problems_solved / 5
    floor_batches = problems_solved // 2
    topics = ["variables", "data_types", "type_casting", "formatted_io"]
    metadata = {
        "student": student_name,
        "problems_solved": problems_solved,
        "hours_practiced": hours_practiced,
        "python3_ready": python3_ready,
        "completion_pct": round(score_ratio * 100.0, 2),
        "pair_batches_floor": floor_batches,
        "topics_count": len(topics),
    }
    return topics, metadata


def main():
    demo = "--demo" in sys.argv
    if demo:
        name = "SURENDHAR S"
        solved_raw = "5"
        hours_raw = "3.5"
        ready_raw = "no"
    else:
        name = get_input("Enter student name: ").strip()
        solved_raw = get_input("Enter exercises solved (0-5): ").strip()
        hours_raw = get_input("Enter study hours (e.g. 3.5): ").strip()
        ready_raw = get_input("Is Python 3 installed? (yes/no): ").strip()

    problems_solved = int(solved_raw)
    hours_practiced = float(hours_raw)
    python3_ready = ready_raw.lower() in ("yes", "y", "true", "1")

    topics, meta = analyze_student_metrics(
        name, problems_solved, hours_practiced, python3_ready
    )

    print("=== DAY 3: VARIABLES, DATA TYPES & FORMATTED I/O ===")
    print("Student Name        :", meta["student"], "| type:", type(meta["student"]).__name__)
    print("Problems Solved     :", meta["problems_solved"], "| type:", type(meta["problems_solved"]).__name__)
    print("Hours Practiced     :", meta["hours_practiced"], "| type:", type(meta["hours_practiced"]).__name__)
    print("Python 3 Ready Flag :", meta["python3_ready"], "| type:", type(meta["python3_ready"]).__name__)
    print("Topics Practised    :", topics, "| type:", type(topics).__name__)
    print("True Division (n/5) :", problems_solved / 5, "-> Completion %:", meta["completion_pct"])
    print("Floor Division (n//2):", meta["pair_batches_floor"])


if __name__ == "__main__":
    main()
