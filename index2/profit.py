
import datetime
import os
import sys


class ProfitSystem:

    def __init__(self):
        self.report_file = "daily_report.txt"
        self.running = True

    def clear_screen(self):
        os.system("cls" if os.name == "nt" else "clear")

    def banner(self):
        print("=" * 60)
        print("COSTUMED CAT PROFIT MANAGEMENT SYSTEM")
        print("=" * 60)

    def pause(self):
        input("Press Enter to continue...")

    def get_current_date(self):
        return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def get_int(self, prompt):
        while True:
            try:
                value = int(input(prompt))
                if value < 0:
                    print("Value cannot be negative.")
                else:
                    return value
            except ValueError:
                print("Invalid number. Try again.")

    def get_float(self, prompt):
        while True:
            try:
                value = float(input(prompt))
                if value < 0:
                    print("Value cannot be negative.")
                else:
                    return value
            except ValueError:
                print("Invalid amount. Try again.")

    def calculate_revenue(self, quantity, price):
        return quantity * price

    def calculate_profit(self, revenue, expenses):
        return revenue - expenses

    def calculate_tax(self, profit):
        if profit > 0:
            return profit * 0.06
        return 0

    def generate_report(self, quantity, price, revenue, expenses, profit, tax):
        print()
        print("DAILY REPORT")
        print("-" * 40)
        print("Fish Sold       :", quantity)
        print("Price per Fish  :", price)
        print("Revenue         :", revenue)
        print("Expenses        :", expenses)
        print("Net Profit      :", profit)
        print("Tax             :", tax)
        print("-" * 40)

        if profit > 200:
            print("Excellent performance.")
        elif profit > 0:
            print("Positive result.")
        elif profit == 0:
            print("Break even.")
        else:
            print("Loss recorded.")

    def save_report(self, quantity, price, revenue, expenses, profit, tax):
        with open(self.report_file, "a") as file:
            file.write("Date: " + self.get_current_date() + "\n")
            file.write("Fish Sold: " + str(quantity) + "\n")
            file.write("Price per Fish: " + str(price) + "\n")
            file.write("Revenue: " + str(revenue) + "\n")
            file.write("Expenses: " + str(expenses) + "\n")
            file.write("Net Profit: " + str(profit) + "\n")
            file.write("Tax: " + str(tax) + "\n")
            file.write("-" * 40 + "\n")

    def show_history(self):
        if not os.path.exists(self.report_file):
            print("No reports found.")
            return

        with open(self.report_file, "r") as file:
            print()
            print("REPORT HISTORY")
            print("-" * 40)
            print(file.read())

    def about(self):
        print()
        print("ABOUT")
        print("-" * 40)
        print("Developer: costumedcat6767")
        print("This is a beginner Python project.")
        print("Purpose: estimate daily shop profit.")
        print("Future improvements may include database support.")
        print("-" * 40)

    def monthly_summary(self):
        if not os.path.exists(self.report_file):
            print("No data available.")
            return

        total_profit = 0
        count = 0

        with open(self.report_file, "r") as file:
            lines = file.readlines()

        for line in lines:
            if line.startswith("Net Profit:"):
                try:
                    value = float(line.split(":")[1].strip())
                    total_profit += value
                    count += 1
                except:
                    pass

        print()
        print("MONTHLY SUMMARY")
        print("-" * 40)
        print("Total Days Recorded:", count)
        print("Total Profit:", total_profit)
        print("-" * 40)

    def run_calculation(self):
        self.clear_screen()
        self.banner()

        quantity = self.get_int("Enter number of fish sold: ")
        price = self.get_float("Enter price per fish: ")
        expenses = self.get_float("Enter total expenses: ")

        revenue = self.calculate_revenue(quantity, price)
        profit = self.calculate_profit(revenue, expenses)
        tax = self.calculate_tax(profit)

        self.generate_report(quantity, price, revenue, expenses, profit, tax)

        choice = input("Save report? (y/n): ").lower()
        if choice == "y":
            self.save_report(quantity, price, revenue, expenses, profit, tax)

        self.pause()

    def export_summary(self):
        filename = "summary_export.txt"
        if not os.path.exists(self.report_file):
            print("No data to export.")
            return

        with open(self.report_file, "r") as source:
            data = source.read()

        with open(filename, "w") as target:
            target.write("Exported Summary\n")
            target.write(data)

        print("Summary exported to", filename)

    def exit_program(self):
        print("Exiting program.")
        self.running = False

    def menu(self):
        while self.running:
            self.clear_screen()
            self.banner()
            print("1. Calculate Daily Profit")
            print("2. View Report History")
            print("3. Monthly Summary")
            print("4. Export Summary")
            print("5. About")
            print("6. Exit")
            print("-" * 60)

            choice = input("Select option: ")

            if choice == "1":
                self.run_calculation()
            elif choice == "2":
                self.show_history()
                self.pause()
            elif choice == "3":
                self.monthly_summary()
                self.pause()
            elif choice == "4":
                self.export_summary()
                self.pause()
            elif choice == "5":
                self.about()
                self.pause()
            elif choice == "6":
                self.exit_program()
            else:
                print("Invalid selection.")
                self.pause()


def main():
    system = ProfitSystem()
    system.menu()


if __name__ == "__main__":
    main()

