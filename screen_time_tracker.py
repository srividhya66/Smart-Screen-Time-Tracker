import csv

apps = {}

while True:
    print("\n===== SCREEN TIME TRACKER =====")
    print("1. Add App Usage")
    print("2. View Report")
    print("3. Save Report")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        app_name = input("Enter App Name: ")
        time_spent = float(input("Enter Time Spent (in hours): "))

        if app_name in apps:
            apps[app_name] += time_spent
        else:
            apps[app_name] = time_spent

        print("Usage added successfully!")

    elif choice == "2":
        if not apps:
            print("No usage data found.")
        else:
            total_time = sum(apps.values())

            print("\n===== DAILY REPORT =====")
            for app, hours in apps.items():
                print(f"{app}: {hours} hours")

            print(f"\nTotal Screen Time: {total_time:.2f} hours")

            productive_apps = ["VS Code", "Python", "Chrome Study", "Jupyter"]
            productive_time = sum(
                hours for app, hours in apps.items()
                if app in productive_apps
            )

            productivity_score = (productive_time / total_time) * 100 if total_time > 0 else 0

            print(f"Productive Time: {productive_time:.2f} hours")
            print(f"Productivity Score: {productivity_score:.2f}%")

    elif choice == "3":
        with open("screen_time_report.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Application", "Hours"])

            for app, hours in apps.items():
                writer.writerow([app, hours])

        print("Report saved as screen_time_report.csv")

    elif choice == "4":
        print("Thank you for using Screen Time Tracker!")
        break

    else:
        print("Invalid choice. Please try again.")