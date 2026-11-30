<div align="center">

# 🧰 Multi-Utility Toolkit

### A Modular Python Application

**A menu-driven toolkit for date & time, mathematics, random data, UUIDs, file handling, and module exploration.**

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Project](https://img.shields.io/badge/Project-Academic%20Practical-6C63FF?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-2EA44F?style=for-the-badge)

</div>

---

## 📌 Project Information

| Field | Details |
|---|---|
| **Project Name** | Multi-Utility Toolkit |
| **Practical** | PR. 7 – Modular & Packager |
| **Language** | Python |
| **Author** | **Prince Shah** |
| **Guided By** | **Girish Gondaliya** |
| **Project Type** | Console-based Application |

## 📖 Overview

The **Multi-Utility Toolkit** is a Python-based application that combines multiple useful tools in one menu-driven program. It demonstrates Python's modular programming approach by using built-in modules, custom modules, and a package structure.

The toolkit provides utilities for date and time operations, mathematical calculations, random data generation, unique identifier creation, text-file management, and dynamic module exploration.

## 🎯 Objectives

- Explore Python built-in modules such as `datetime`, `time`, `math`, `random`, and `uuid`.
- Create reusable custom modules for file and mathematical operations.
- Organize custom modules inside a Python package using `__init__.py`.
- Apply the `if __name__ == "__main__":` programming pattern.
- Explore module attributes dynamically with `dir()`.
- Build a menu-driven user interface.

## ✨ Features

| No. | Module / Feature | Description |
|:---:|---|---|
| 01 | 🕒 Datetime and Time | Current date/time, date difference, custom formatting, stopwatch and countdown timer |
| 02 | ➗ Mathematical Operations | Factorial, compound interest, trigonometry and geometric areas |
| 03 | 🎲 Random Data Generation | Random numbers, lists, passwords and OTPs |
| 04 | 🆔 UUID Generator | Generates unique identifiers using UUID4 |
| 05 | 📁 File Operations | Create, write, read and append text files |
| 06 | 🔍 Module Exploration | Displays module attributes using `dir()` |

## 🗂️ Project Structure

```text
Multi-Utility-Toolkit/
│
├── main.py
├── README.md
├── .gitignore
│
├── toolkit/
│   ├── __init__.py
│   ├── file_utils.py
│   └── math_utils.py
│
└── data/
    └── (files created by the application)
```

## ⚙️ Technologies & Modules

**Programming Language:** Python

**Built-in modules:**
- `datetime` – date and time operations
- `time` – stopwatch and countdown timer
- `math` – mathematical calculations
- `random` – random data generation
- `uuid` – unique identifier generation
- `dir()` – dynamic module attribute exploration

**Custom package:** `toolkit`

- `file_utils.py` – file handling functions
- `math_utils.py` – mathematical utility functions
- `__init__.py` – package initialization

## 🚀 How to Run

1. Install Python on your computer.
2. Download or clone this repository.
3. Open the project folder in VS Code or terminal.
4. Run the following command:

```bash
python main.py
```

No external Python packages are required.

---

## 🖥️ Example Console Output

The following console examples are kept in the same format and with the same sample values as the project practical reference.

### 1. Main Menu

```text
============================
Welcome to Multi-Utility Toolkit
============================
Choose an option:
1. Datetime and Time Operations
2. Mathematical Operations
3. Random Data Generation
4. Generate Unique Identifiers (UUID)
5. File Operations (Custom Module)
6. Explore Module Attributes (dir())
7. Exit
============================
Enter your choice: 1
```

### 2. Datetime and Time Operations

```text
Datetime and Time Operations:
1. Display current date and time
2. Calculate difference between two dates/times
3. Format date into custom format
4. Stopwatch
5. Countdown Timer
6. Back to Main Menu
Enter your choice: 1

Current Date and Time: 2025-01-04 10:15:30
============================
Enter your choice: 2

Enter the first date (YYYY-MM-DD): 2024-12-25
Enter the second date (YYYY-MM-DD): 2025-01-04
Difference: 10 days
============================
Enter your choice: 6
```

### 3. Mathematical Operations

```text
Mathematical Operations:
1. Calculate Factorial
2. Solve Compound Interest
3. Trigonometric Calculations
4. Area of Geometric Shapes
5. Back to Main Menu
Enter your choice: 1

Enter a number: 5
Factorial: 120
==========================
Enter your choice: 2

Enter principal amount: 1000
Enter rate of interest (in %): 5
Enter time (in years): 2
Compound Interest: 1102.50
==========================
Enter your choice: 5
```

### 4. Random Data Generation

```text
Random Data Generation:
1. Generate Random Number
2. Generate Random List
3. Create Random Password
4. Generate Random OTP
5. Back to Main Menu
Enter your choice: 3

Enter password length: 8
Generated Password: Kd8@qzP!
==========================
Enter your choice: 5
```

### 5. Generate Unique Identifiers (UUID)

```text
Generate Unique Identifiers:

Generated UUID: f47ac10b-58cc-4372-a567-0e02b2c3d479
==========================
Enter your choice: 3
```

### 6. File Operations (Custom Module)

```text
File Operations:
1. Create a new file
2. Write to a file
3. Read from a file
4. Append to a file
5. Back to Main Menu
Enter your choice: 1

Enter file name: example.txt
File created successfully!
==========================
Enter your choice: 2

Enter file name: example.txt
Enter data to write: This is a sample file.
Data written successfully!
==========================
Enter your choice: 3

Enter file name: example.txt
File Content:
This is a sample file.
==========================
Enter your choice: 5
```

### 7. Explore Module Attributes (dir())

```text
Explore Module Attributes:
Enter module name to explore: math
Available Attributes in math module:
['acos', 'acosh', 'asin', 'asinh', 'atan', 'atanh', 'ceil', 'comb', 'copysign',
'cos', ...]

==========================
```

### 8. Exit

```text
============================
Thank you for using the Multi-Utility Toolkit!
============================
```

> **Note:** The console output above follows the sample values shown in the practical reference. Random values, passwords, UUIDs, and current date/time may be different when the program is executed.

## 🧠 Python Concepts Demonstrated

- **Modules:** Separate Python files containing reusable functions.
- **Packages:** A folder containing related Python modules.
- **`__init__.py`:** Initializes the custom package.
- **`__name__` and `__main__`:** Control code execution when a script is run directly.
- **`dir()`:** Displays the attributes available in a module.
- **Exception Handling:** Handles invalid input and file-related errors.

## 📂 File Storage

Files created through the File Operations menu are stored in the project's `data/` directory. This keeps generated text files separate from the Python source code.

## 🔮 Future Improvements

- Add a graphical user interface (GUI).
- Add more mathematical and unit-conversion tools.
- Save calculation results in reports.
- Add automated testing.
- Support more file formats.

## 👨‍💻 Author

**Prince Shah**

**Guided By:** Girish Gondaliya

**Project:** Multi-Utility Toolkit

---

<div align="center">

**Made with Python 🐍**

*Learning modular programming, one utility at a time.*

</div>
