
import argparse

def calculate_result(name, marks):
    total = sum(marks)
    percentage = total / len(marks)

    if percentage >= 35:
        result = "PASS"
    else:
        result = "FAIL"

    return {
        "name": name,
        "total": total,
        "percentage": percentage,
        "result": result
    }


def main():
    parser = argparse.ArgumentParser(
        description="Student Marks Calculator"
    )

    parser.add_argument("--name", required=True, help="Student name")
    parser.add_argument(
        "--marks",
        required=True,
        nargs="+",
        type=float,
        help="Enter subject marks"
    )

    args = parser.parse_args()

    if not args.marks or any(mark < 0 or mark > 100 for mark in args.marks):
        parser.error("Marks must be between 0 and 100.")

    student = calculate_result(args.name, args.marks)

    print("\n--- Student Result ---")
    print("Name:", student["name"])
    print("Total Marks:", student["total"])
    print("Percentage:", round(student["percentage"], 2), "%")
    print("Result:", student["result"])


if __name__ == "__main__":
    main()
