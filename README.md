# Smart Electricity Consumption Monitoring and Bill Calculation System

A simple B.Tech mini project built with Python Flask, SQLite, HTML and CSS.

## Features

- Enter previous and current electricity meter readings
- Automatically calculate consumed units
- Calculate estimated electricity bill using configurable tariff slabs
- Store readings in SQLite database
- View recent records
- Delete individual records
- Clear all records
- Dashboard showing total consumption and estimated bills
- Responsive web interface

## Software Requirements

- Windows 10/11
- Python 3.10 or newer
- VS Code (recommended)
- A web browser

## Installation

Open Command Prompt inside this project folder.

### 1. Create a virtual environment

```bash
python -m venv venv
```

### 2. Activate it

Windows:

```bash
venv\Scripts\activate
```

### 3. Install Flask

```bash
pip install -r requirements.txt
```

### 4. Run the project

```bash
python app.py
```

### 5. Open the website

Go to:

http://127.0.0.1:5000

The SQLite database file `electricity.db` will be created automatically.

## Example

Previous meter reading = 1250

Current meter reading = 1400

Consumption:

1400 - 1250 = 150 units

The program then calculates the estimated bill using the slabs in `app.py`.

## Important

The tariff values in this project are only example educational values. Electricity tariffs vary by electricity provider and location. For a college project, explain that the tariff table is configurable.

## Suggested B.Tech Project Title

Smart Electricity Consumption Monitoring and Bill Calculation System Using Python and Web Technologies

## Future Scope

- Add user login
- Add monthly charts
- Add PDF bill generation
- Add email/SMS alerts
- Connect an IoT smart meter
- Add live voltage/current/power readings
- Add prediction of next month's electricity consumption
