# Personal Journal Manager

## 📖 Project Overview

**Personal Journal Manager** is a Python-based command-line application that allows users to maintain a personal journal. Users can add journal entries, view saved entries, search for specific entries, and delete all journal records when needed.

The project demonstrates the use of:

* File handling
* Exception handling
* Object-Oriented Programming (OOP)
* Date and time management
* User input validation

---

## ✨ Features

### 1. Add a New Entry

* Allows users to write a journal entry.
* Automatically adds a timestamp to each entry.
* Saves entries to a text file (`Journal.txt`).

### 2. View All Entries

* Displays all saved journal entries.
* Handles cases where the journal file does not exist.

### 3. Search for an Entry

* Search journal entries using:

  * Keywords
  * Dates
* Case-insensitive search functionality.

### 4. Delete All Entries

* Permanently deletes the journal file.
* Includes confirmation before deletion.

### 5. Exit Application

* Safely exits the program.

---

## 🛠 Technologies Used

* **Python 3**
* **os module** – File operations
* **datetime module** – Timestamp generation

---

## 📂 Project Structure

```text
project6.py
│
├── JournalManager Class
│   ├── add_entry()
│   ├── view_all_entries()
│   ├── search_entry()
│   └── delete_all_entries()
│
└── main()
```

---

## 🚀 How to Run

### Step 1: Clone or Download

Save the file as:

```text
project6.py
```

### Step 2: Open Terminal

Navigate to the project folder.

### Step 3: Run the Program

```bash
python project6.py
```

---

## 📋 Menu Options

```text
Welcome to Personal Journal Manager!

1. Add a New Entry
2. View All Entries
3. Search for an Entry
4. Delete All Entries
5. Exit
```

---

## 💾 Journal File

The application stores entries in:

```text
Journal.txt
```

Example entry:

```text
[2026-06-11 10:30:25] Today I learned Python file handling.
```

---

## ⚠ Error Handling

The application handles:

* Empty journal entries
* Missing journal file
* Permission errors
* Invalid menu selections
* Unexpected runtime errors

---

## 🔮 Future Enhancements

* Edit existing entries
* Delete specific entries
* Export journal entries to PDF
* Password protection
* Multiple journal categories
* Entry statistics and analytics

---

## 📚 Learning Concepts Covered

* Classes and Objects
* Methods and Attributes
* File Reading/Writing
* Exception Handling
* Loops and Conditional Statements
* Date & Time Formatting
* User Interaction in CLI Applications

---

## 👨‍💻 Author

Personal Journal Manager Project developed using Python for practicing file handling and Object-Oriented Programming concepts.
