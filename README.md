# Rail Sathi - PNR Status Checker

Rail Sathi is a Command Line Application built with Python using the Requests library and RapidAPI. It allows users to check Indian Railway PNR status and passenger details directly from the terminal.

---

## Features

- Check Railway PNR Status
- View Train Information
- View Passenger Details
- HTTP Exception Handling
- Connection Error Handling
- Timeout Handling
- Menu Driven Interface
- Clean Command Line Output

---

## Technologies Used

- Python 3
- Requests
- RapidAPI
- JSON

---

## Project Structure

```
Rail-Sathi/
│
├── main.py
├── README.md

```

---

## Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/rail-sathi.git
```

Move to the project directory

```bash
cd rail-sathi
```

Install the required library

```bash
pip install requests
```

---

## Running the Project

```bash
python main.py
```

---

## Requirements

- Python 3.x
- Requests Library
- RapidAPI Key
- Valid Indian Railway PNR Number

When the application starts, enter your RapidAPI Key followed by a valid 10-digit PNR number.

---

## Sample Output

```
----- RAIL SATHI -----

1. Check PNR Status
2. Passenger Details
3. Exit
```

Example

```
Train Number : 17221

Train Name : COA LTT EXPRESS

Date : 03-09-2022

Source : Kakinada

Reservation Upto : Secunderabad Junction

Coach Class : 3A

Total Passengers : 1

Chart Status : Not Prepared
```

Passenger Details

```
---------- PASSENGER DETAILS ----------

Serial Number : 1

Ticket Status : Confirm

Coach : B5

Berth : 55
```

---

## Python Concepts Used

- Functions
- Function Arguments
- Return Statement
- Variables
- While Loop
- For Loop
- Dictionaries
- Lists
- Nested JSON Parsing
- Conditional Statements
- Exception Handling
- API Integration

---

## API Used

- RapidAPI
- Indian Railway PNR Status API

---

## Future Improvements

- Train Running Status
- Live Train Location
- Train Schedule
- Save PNR History
- GUI Version
- Flask Web Version

---

## Author

**Harsh Kumar Shukla**

GitHub: https://github.com/HaRsHShUkLa-77

---

If you found this project useful, consider giving it a star.
