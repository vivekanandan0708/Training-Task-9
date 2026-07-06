import json
import os


class AchievementTracker:
    def __init__(self, filename):
        self.filename = filename
        self.records = self.load_data()

    def load_data(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r") as file:
                    return json.load(file)
            except json.JSONDecodeError:
                return {}
        return {}

    def save_data(self):
        with open(self.filename, "w") as file:
            json.dump(self.records, file, indent=4)

    def add_achievement(self):
        name = input("Enter Candidate Name: ").strip()
        achievement = input("Enter Achievement: ").strip()

        if name not in self.records:
            self.records[name] = []

        self.records[name].append(achievement)
        self.save_data()

        print("\nAchievement added successfully.\n")

    def update_achievement(self):
        name = input("Enter Candidate Name: ").strip()

        if name not in self.records:
            print("\nCandidate not found.\n")
            return

        print("\nCurrent Achievements:")
        for i, item in enumerate(self.records[name], start=1):
            print(f"{i}. {item}")

        try:
            choice = int(input("\nEnter achievement number to update: "))

            if 1 <= choice <= len(self.records[name]):
                new_value = input("Enter New Achievement: ").strip()
                self.records[name][choice - 1] = new_value
                self.save_data()
                print("\nAchievement updated successfully.\n")
            else:
                print("\nInvalid choice.\n")

        except ValueError:
            print("\nPlease enter a valid number.\n")

    def display_history(self):
        name = input("Enter Candidate Name: ").strip()

        if name not in self.records:
            print("\nCandidate not found.\n")
            return

        print(f"\nAchievement History of {name}")
        print("-" * 35)

        for achievement in self.records[name]:
            print("-", achievement)

        print()

    def generate_report(self):
        print("\n========== ACHIEVEMENT REPORT ==========\n")

        if not self.records:
            print("No records available.\n")
            return

        total = 0

        for name, achievements in self.records.items():
            print(name)
            for achievement in achievements:
                print("  -", achievement)
                total += 1
            print()

        print("-----------------------------------")
        print("Total Candidates :", len(self.records))
        print("Total Achievements :", total)
        print("-----------------------------------\n")


def menu():
    tracker = AchievementTracker("achievements.json")

    while True:

        print("========== Candidate Achievement Tracker ==========")
        print("1. Add Achievement")
        print("2. Update Achievement")
        print("3. Display Achievement History")
        print("4. Generate Report")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            tracker.add_achievement()

        elif choice == "2":
            tracker.update_achievement()

        elif choice == "3":
            tracker.display_history()

        elif choice == "4":
            tracker.generate_report()

        elif choice == "5":
            print("\nThank you!\n")
            break

        else:
            print("\nInvalid choice.\n")


if __name__ == "__main__":
    menu()