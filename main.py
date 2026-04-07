from log_manager import TamperEvidentLog


def menu():
    log_system = TamperEvidentLog()

    while True:
        print("\n===== Tamper-Evident Logging System =====")
        print("1. Add Log Entry")
        print("2. Verify Logs")
        print("3. Display Logs")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            event_type = input("Enter event type (e.g., LOGIN, TRANSACTION): ")
            description = input("Enter description: ")
            log_system.add_log(event_type, description)

        elif choice == "2":
            log_system.verify_logs()

        elif choice == "3":
            log_system.display_logs()

        elif choice == "4":
            print("Exiting...")
            break

        else:
            print("❌ Invalid choice. Try again.")


if __name__ == "__main__":
    menu()