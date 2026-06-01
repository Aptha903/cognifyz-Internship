# Cognifyz Python Programming Internship

This repository contains Python tasks completed as part of the **Cognifyz Technologies Python Programming Internship**. The project is organized into two levels, each covering progressively advanced Python concepts.

---

## 📁 Project Structure

```
cognifyz-internship/
│
├── customers-100.csv          # Sample dataset used for data visualization
│
├── level-1/
│   ├── simple calculator.py   # Task 1 – Basic arithmetic calculator
│   ├── temperature.py         # Task 2 – Temperature unit converter
│   ├── Reversingstring.py     # Task 3 – String reversal
│   ├── email checker.py       # Task 4 – Email address validator
│   └── string palindrome.py   # Task 5 – Palindrome checker
│
└── level-3/
    ├── automate a task.py         # Task 1 – File organizer automation
    ├── datavisualization tool.py  # Task 2 – Interactive data visualization
    ├── web scraper.py             # Task 3 – Web scraper using BeautifulSoup
    └── outputs.jpg                # Sample output screenshot
```

---

## 🔰 Level 1 – Python Basics

### ✅ Task 1 – Simple Calculator (`simple calculator.py`)
A command-line calculator that takes two numbers and an operator (`+`, `-`, `*`, `/`) as input and displays the result.

### ✅ Task 2 – Temperature Converter (`temperature.py`)
Converts temperatures between **Celsius** and **Fahrenheit** based on user input.

### ✅ Task 3 – String Reversal (`Reversingstring.py`)
Reverses a given string using Python slicing.

### ✅ Task 4 – Email Validator (`email checker.py`)
Uses **regular expressions** (`re` module) to validate whether a given email address follows the standard format.

### ✅ Task 5 – Palindrome Checker (`string palindrome.py`)
Checks whether a given string is a palindrome (ignores spaces and case).

---

## 🚀 Level 3 – Advanced Python Tasks

### ✅ Task 1 – File Organizer Automation (`automate a task.py`)
Automatically organizes files in a specified folder into categorized subfolders:
- **Images** – `.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`
- **Documents** – `.pdf`, `.docx`, `.txt`, `.pptx`, `.xlsx`
- **Videos** – `.mp4`, `.mov`, `.avi`, `.mkv`
- **Music** – `.mp3`, `.wav`, `.aac`
- **Archives** – `.zip`, `.rar`, `.tar`, `.gz`
- **Scripts** – `.py`, `.js`, `.java`, `.c`, `.cpp`, `.html`, `.css`
- **Others** – All remaining file types

### ✅ Task 2 – Data Visualization Tool (`datavisualization tool.py`)
An interactive CLI tool that:
- Loads any CSV file
- Displays available columns
- Lets the user choose a chart type: **Scatter Plot**, **Bar Chart**, **Line Chart**, or **Histogram**
- Renders the chart using **Plotly**

**Dependencies:** `pandas`, `plotly`

### ✅ Task 3 – Web Scraper (`web scraper.py`)
Scrapes quotes and author names from [quotes.toscrape.com](https://quotes.toscrape.com/) using `requests` and `BeautifulSoup`.

**Dependencies:** `requests`, `beautifulsoup4`

---

## 🛠️ Requirements

Install all dependencies with:

```bash
pip install pandas plotly requests beautifulsoup4
```

---

## ▶️ How to Run

```bash
# Level 1 examples
python "level-1/simple calculator.py"
python "level-1/temperature.py"
python "level-1/string palindrome.py"
python "level-1/email checker.py"

# Level 3 examples
python "level-3/automate a task.py"
python "level-3/datavisualization tool.py"
python "level-3/web scraper.py"
```

> **Note:** Before running `automate a task.py`, update the `folder_to_organize` variable at the bottom of the script to point to your target folder path.

---

## 🏢 About Cognifyz Technologies

Cognifyz Technologies is a technology company focused on data science, AI, ML, and software development. This internship project was completed as part of their Python Programming track.

---

## 👤 Author

**Aptha H P**  
Python Programming Intern – Cognifyz Technologies
