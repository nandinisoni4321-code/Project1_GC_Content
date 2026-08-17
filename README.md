# 🧬 DNA GC Content Calculator

## 📌 Project Overview

This is a beginner-level bioinformatics project developed using Python.

The program takes a DNA sequence as input, validates whether it contains only valid DNA bases (A, T, G, C), and calculates its GC content.

## 🧪 What is GC Content?

GC content is the percentage of guanine (G) and cytosine (C) bases present in a DNA sequence.

### Formula

GC Content = ((G + C) / Total DNA bases) × 100

For example:

DNA sequence: "ATGCGTAC"

- G = 2
- C = 2
- Total bases = 8

GC Content = (4 / 8) × 100 = 50%

## ✨ Features

- Accepts DNA sequence from the user
- Converts lowercase sequences to uppercase
- Validates DNA bases
- Calculates GC content
- Handles empty or invalid sequences
- Displays GC content to two decimal places

## 🛠️ Technologies Used

- Python
- Python Sets
- Python Strings
- Functions
- Conditional Statements

## ▶️ How to Run

1. Make sure Python is installed.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:

```bash
python gc_content.py

Enter a DNA sequence when prompted. 
Example
Input
ATGCGTAC
Output
DNA sequence: ATGCGTAC
GC content: 50.00%

What I Learned

Through this project, I practiced:

Python functions
String manipulation
count()
len()
Sets and issubset()
Input validation
Conditional statements
f-string formatting
Basic bioinformatics sequence analysis
Future Improvements

Possible future improvements include:

Reading DNA sequences from FASTA files
Processing multiple sequences
Adding graphical visualization
Generating a results report