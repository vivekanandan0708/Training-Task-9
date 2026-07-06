import json

FILE_NAME = "question_bank.json"
REPORT_FILE = "question_bank_report.txt"


# Load question data
def load_questions():
    try:
        with open(FILE_NAME, "r") as file:
            questions = json.load(file)

            if len(questions) == 0:
                print("\nQuestion bank is empty.\n")
                return []

            return questions

    except FileNotFoundError:
        print("\nQuestion bank file not found.\n")
        return []

    except json.JSONDecodeError:
        print("\nInvalid question bank file.\n")
        return []


# Count questions category wise
def category_statistics(questions):
    stats = {}

    for item in questions:
        category = item.get("category", "Unknown")

        if category in stats:
            stats[category] += 1
        else:
            stats[category] = 1

    return stats


# Display statistics
def display_statistics(stats):

    print("\n========== QUESTION BANK STATISTICS ==========\n")

    total = 0

    for category, count in stats.items():
        print(f"{category:<15} : {count}")
        total += count

    print("--------------------------------------")
    print("Total Questions :", total)
    print("--------------------------------------")


# Export report
def export_report(stats):

    total = sum(stats.values())

    with open(REPORT_FILE, "w") as file:

        file.write("QUESTION BANK REPORT\n")
        file.write("=============================\n\n")

        for category, count in stats.items():
            file.write(f"{category} : {count}\n")

        file.write("\n")
        file.write(f"Total Questions : {total}\n")

    print("\nReport exported successfully.")
    print("File Name:", REPORT_FILE)


def main():

    questions = load_questions()

    if not questions:
        return

    stats = category_statistics(questions)

    display_statistics(stats)

    export_report(stats)


if __name__ == "__main__":
    main()