"""
Multi-Utility Toolkit
A menu-driven Python project demonstrating built-in modules,
custom modules, packages, and dynamic module exploration.
"""

from datetime import datetime
import importlib

from toolkit import file_utils, math_utils


def datetime_menu():
    while True:
        print("\n--- DATETIME & TIME OPERATIONS ---")
        print("1. Display current date and time")
        print("2. Difference between two dates")
        print("3. Format current date")
        print("4. Stopwatch")
        print("5. Countdown timer")
        print("6. Back to main menu")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            print("Current Date and Time:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        elif choice == "2":
            try:
                first = datetime.strptime(input("First date (YYYY-MM-DD): "), "%Y-%m-%d")
                second = datetime.strptime(input("Second date (YYYY-MM-DD): "), "%Y-%m-%d")
                print("Difference:", abs((second - first).days), "days")
            except ValueError:
                print("Invalid date. Please use YYYY-MM-DD.")
        elif choice == "3":
            fmt = input("Enter format (default: %d-%m-%Y %I:%M %p): ").strip()
            fmt = fmt or "%d-%m-%Y %I:%M %p"
            try:
                print("Formatted Date:", datetime.now().strftime(fmt))
            except ValueError:
                print("Invalid date format.")
        elif choice == "4":
            import time
            input("Press Enter to start the stopwatch...")
            start = time.perf_counter()
            input("Press Enter to stop...")
            print(f"Elapsed time: {time.perf_counter() - start:.2f} seconds")
        elif choice == "5":
            import time
            try:
                seconds = int(input("Countdown duration in seconds: "))
                if not 0 <= seconds <= 3600:
                    print("Please enter a value from 0 to 3600 seconds.")
                    continue
                for remaining in range(seconds, 0, -1):
                    print(f"\rTime left: {remaining:3d} seconds", end="", flush=True)
                    time.sleep(1)
                print("\nCountdown complete!")
            except ValueError:
                print("Please enter a whole number.")
        elif choice == "6":
            break
        else:
            print("Invalid choice. Try again.")


def math_menu():
    while True:
        print("\n--- MATHEMATICAL OPERATIONS ---")
        print("1. Factorial")
        print("2. Compound interest")
        print("3. Trigonometry")
        print("4. Area of geometric shapes")
        print("5. Back to main menu")
        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                n = int(input("Enter a non-negative integer: "))
                print("Factorial:", math_utils.factorial(n))
            elif choice == "2":
                p = float(input("Principal amount: "))
                rate = float(input("Annual interest rate (%): "))
                years = float(input("Time (years): "))
                frequency = int(input("Compounding periods per year (default 1): ") or "1")
                amount = math_utils.compound_amount(p, rate, years, frequency)
                print(f"Final amount: {amount:.2f}")
                print(f"Compound interest: {amount - p:.2f}")
            elif choice == "3":
                angle = float(input("Angle in degrees: "))
                print(f"sin({angle}) = {math_utils.trig_value('sin', angle):.6f}")
                print(f"cos({angle}) = {math_utils.trig_value('cos', angle):.6f}")
                print(f"tan({angle}) = {math_utils.trig_value('tan', angle):.6f}")
            elif choice == "4":
                print("1. Circle  2. Rectangle  3. Triangle")
                shape = input("Choose shape: ").strip()
                if shape == "1":
                    radius = float(input("Radius: "))
                    area = math_utils.area_circle(radius)
                elif shape == "2":
                    length = float(input("Length: "))
                    width = float(input("Width: "))
                    area = math_utils.area_rectangle(length, width)
                elif shape == "3":
                    a = float(input("Base: "))
                    h = float(input("Height: "))
                    area = math_utils.area_triangle(a, h)
                else:
                    print("Invalid shape.")
                    continue
                print(f"Area: {area:.2f}")
            elif choice == "5":
                break
            else:
                print("Invalid choice.")
        except (ValueError, ZeroDivisionError) as error:
            print("Input error:", error)


def random_menu():
    import random
    import string

    while True:
        print("\n--- RANDOM DATA GENERATION ---")
        print("1. Random number")
        print("2. Random list")
        print("3. Random password")
        print("4. Random OTP")
        print("5. Random sample from a list")
        print("6. Back to main menu")
        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                low = int(input("Minimum: "))
                high = int(input("Maximum: "))
                print("Random number:", random.randint(low, high))
            elif choice == "2":
                count = int(input("How many numbers? "))
                low = int(input("Minimum value: "))
                high = int(input("Maximum value: "))
                if not 1 <= count <= 1000:
                    raise ValueError("Count must be between 1 and 1000.")
                print("Random list:", [random.randint(low, high) for _ in range(count)])
            elif choice == "3":
                length = int(input("Password length (8-64): "))
                if not 8 <= length <= 64:
                    raise ValueError("Password length must be from 8 to 64.")
                alphabet = string.ascii_letters + string.digits + "!@#$%&*?"
                print("Generated password:", "".join(random.SystemRandom().choice(alphabet) for _ in range(length)))
            elif choice == "4":
                print("Generated OTP:", "".join(random.choices(string.digits, k=6)))
            elif choice == "5":
                items = input("Enter comma-separated items: ").split(",")
                count = int(input("Sample size: "))
                items = [item.strip() for item in items if item.strip()]
                if not 1 <= count <= len(items):
                    raise ValueError("Sample size must be between 1 and the number of items.")
                print("Random sample:", random.sample(items, count))
            elif choice == "6":
                break
            else:
                print("Invalid choice.")
        except ValueError as error:
            print("Input error:", error)


def uuid_menu():
    import uuid
    print("\n--- UNIQUE IDENTIFIER (UUID) ---")
    print("Generated UUID4:", uuid.uuid4())


def file_menu():
    while True:
        print("\n--- FILE OPERATIONS (CUSTOM MODULE) ---")
        print("1. Create a file")
        print("2. Write to a file (overwrite)")
        print("3. Read a file")
        print("4. Append to a file")
        print("5. Back to main menu")
        choice = input("Enter your choice: ").strip()
        if choice == "5":
            break
        name = input("File name: ").strip()
        if not name:
            print("File name cannot be empty.")
            continue
        try:
            if choice == "1":
                file_utils.create_file(name)
                print("File created successfully.")
            elif choice == "2":
                content = input("Enter text: ")
                file_utils.write_file(name, content)
                print("Data written successfully.")
            elif choice == "3":
                print("\nFile content:\n" + file_utils.read_file(name))
            elif choice == "4":
                content = input("Enter text to append: ")
                file_utils.append_file(name, content)
                print("Data appended successfully.")
            else:
                print("Invalid choice.")
        except (OSError, FileNotFoundError) as error:
            print("File operation error:", error)


def explore_module():
    module_name = input("Enter module name (e.g. math, random, datetime): ").strip()
    try:
        module = importlib.import_module(module_name)
        attributes = dir(module)
        print(f"\nAttributes in module '{module_name}' ({len(attributes)} found):")
        print(", ".join(attributes[:80]))
        if len(attributes) > 80:
            print("... (showing first 80 attributes)")
    except ImportError:
        print("Module not found. Check the module name and try again.")


def main():
    while True:
        print("\n" + "=" * 46)
        print("       WELCOME TO MULTI-UTILITY TOOLKIT")
        print("=" * 46)
        print("1. Datetime and Time Operations")
        print("2. Mathematical Operations")
        print("3. Random Data Generation")
        print("4. Generate Unique Identifier (UUID)")
        print("5. File Operations (Custom Module)")
        print("6. Explore Module Attributes (dir())")
        print("7. Exit")
        print("=" * 46)
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            datetime_menu()
        elif choice == "2":
            math_menu()
        elif choice == "3":
            random_menu()
        elif choice == "4":
            uuid_menu()
        elif choice == "5":
            file_menu()
        elif choice == "6":
            explore_module()
        elif choice == "7":
            print("\nThank you for using the Multi-Utility Toolkit!")
            break
        else:
            print("Invalid choice. Please select 1-7.")


if __name__ == "__main__":
    main()
