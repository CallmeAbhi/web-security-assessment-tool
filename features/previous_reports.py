import os
REPORTS_FOLDER = "reports"

def previous_reports():
    if not os.path.exists(REPORTS_FOLDER):
        print("\nNo reports folder found.")
        input("\nPress Enter to continue...")
        return
    reports = [
        report
        for report in os.listdir(REPORTS_FOLDER)
        if report.endswith(".txt")
    ]

    if not reports:
        print("\nNo reports found.")
        input("\nPress Enter to continue...")
        return

    print("\n============= Previous Reports =============\n")
    for index, report in enumerate(reports, start=1):
        print(f"{index}. {report}")
    print("\n0. Back")
    while True:
        choice = input("\nChoose report > ").strip()
        if choice == "0":
            return
        if choice.isdigit():
            choice = int(choice)
            if 1 <= choice <= len(reports):
                filepath = os.path.join(
                    REPORTS_FOLDER,
                    reports[choice - 1]
                )
                print("\n" + "=" * 60)
                with open(filepath, "r", encoding="utf-8") as file:
                    print(file.read())
                print("=" * 60)
                input("\nPress Enter to continue...")
                return
        print("Invalid selection.")