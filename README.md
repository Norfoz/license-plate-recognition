# License Plate Recognition — Turkish DFA Validator

A Turkish license plate validator built with a **Deterministic Finite Automaton (DFA)**,
featuring a desktop GUI built with Tkinter.

## How It Works

Turkish license plates follow the format: `[01-81] + [1-3 letters] + [1-4 digits]`

The validator simulates a DFA with the following states:

| State | Description |
|---|---|
| 2 | City code validated, expecting first letter |
| 3 | 1 letter read |
| 4 | 2 letters read |
| 5 | 3 letters read (max) |
| 6-9 | Digit group (1-4 digits) |
| TRAP | Invalid input detected |

**Accept states:** 6, 7, 8, 9

## GUI

Desktop application built with Python Tkinter.
Enter a plate number and validate it instantly with the DFA engine.

## How to Run

```bash
python proje.py
```

> No external libraries needed. Uses Python standard library only.

## Tech Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/Tkinter-GUI-blue?style=flat)

## Course

Formal Languages and Automata Theory — SUBÜ Computer Engineering# license-plate-recognition
