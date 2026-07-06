import json
from datetime import datetime

DATA_FILE = "assessment_records.json"
REPORT_FILE = "assessment_history_report.txt"


def load_records():
    try:
        with open(DATA_FILE, "r") as file:
            records = json.load(file)

            if len(records) == 0:
                print("\nNo assessment records found.")
                return []

            return records

    except FileNotFoundError:
        print("\nAssessment record file not found.")
        return []

    except json.JSONDecodeError:
        print("\nInvalid data format.")
        return []


def sort_records(records):
    return sorted(
        records,
        key=lambda record: datetime.strptime(
            record["completed_on"],
            "%Y-%m-%d %H:%M"
        ),
        reverse=True
    )


def display_records(records):

    print("\n========== ASSESSMENT HISTORY ==========\n")

    for record in records:
        print(f"Candidate   : {record['candidate']}")
        print(f"Assessment  : {record['assessment']}")
        print(f"Score       : {record['score']}")
        print(f"Completed   : {record['completed_on']}")
        print("-" * 40)


def generate_summary(records):

    total = len(records)

    highest = max(records, key=lambda x: x["score"])
    average = sum(r["score"] for r in records) / total

    print("\n========== SUMMARY ==========")
    print("Total Assessments :", total)
    print("Highest Score     :", highest["score"])
    print("Top Candidate     :", highest["candidate"])
    print("Average Score     :", round(average, 2))


def export_report(records):

    total = len(records)
    highest = max(records, key=lambda x: x["score"])
    average = sum(r["score"] for r in records) / total

    with open(REPORT_FILE, "w") as file:

        file.write("ASSESSMENT HISTORY REPORT\n")
        file.write("===============================\n\n")

        for record in records:
            file.write(f"Candidate  : {record['candidate']}\n")
            file.write(f"Assessment : {record['assessment']}\n")
            file.write(f"Score      : {record['score']}\n")
            file.write(f"Completed  : {record['completed_on']}\n")
            file.write("--------------------------------------\n")

        file.write("\nSUMMARY\n")
        file.write("===============================\n")
        file.write(f"Total Assessments : {total}\n")
        file.write(f"Highest Score     : {highest['score']}\n")
        file.write(f"Top Candidate     : {highest['candidate']}\n")
        file.write(f"Average Score     : {round(average,2)}\n")

    print("\nReport exported successfully.")
    print("File Name :", REPORT_FILE)


def main():

    records = load_records()

    if not records:
        return

    records = sort_records(records)

    display_records(records)

    generate_summary(records)

    export_report(records)


if __name__ == "__main__":
    main()