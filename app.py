from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from datetime import datetime

app = Flask(__name__)
app.secret_key = "smart-electricity-demo-key"
DB = "electricity.db"

# Example tariff slabs. Change these values to match your local electricity provider.
def calculate_bill(units):
    units = max(0, float(units))
    remaining = units
    bill = 0.0

    slabs = [
        (50, 3.00),
        (100, 4.00),
        (150, 5.00),
        (200, 6.00),
        (float("inf"), 7.00),
    ]

    previous_limit = 0
    for limit, rate in slabs:
        slab_units = min(remaining, limit - previous_limit)
        if slab_units > 0:
            bill += slab_units * rate
            remaining -= slab_units
        previous_limit = limit
        if remaining <= 0:
            break

    fixed_charge = 50.0
    total = bill + fixed_charge
    return round(bill, 2), fixed_charge, round(total, 2)


def init_db():
    conn = sqlite3.connect(DB)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            previous_reading REAL NOT NULL,
            current_reading REAL NOT NULL,
            units REAL NOT NULL,
            energy_charge REAL NOT NULL,
            fixed_charge REAL NOT NULL,
            total_bill REAL NOT NULL,
            reading_date TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


@app.route("/")
def index():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    readings = conn.execute(
        "SELECT * FROM readings ORDER BY id DESC LIMIT 12"
    ).fetchall()
    conn.close()

    total_units = round(sum(r["units"] for r in readings), 2)
    total_bills = round(sum(r["total_bill"] for r in readings), 2)

    return render_template(
        "index.html",
        readings=readings,
        total_units=total_units,
        total_bills=total_bills
    )


@app.route("/add", methods=["POST"])
def add_reading():
    try:
        previous = float(request.form["previous_reading"])
        current = float(request.form["current_reading"])

        if previous < 0 or current < 0:
            raise ValueError
        if current < previous:
            flash("Current meter reading must be greater than or equal to previous reading.", "error")
            return redirect(url_for("index"))

        units = round(current - previous, 2)
        energy_charge, fixed_charge, total = calculate_bill(units)

        conn = sqlite3.connect(DB)
        conn.execute("""
            INSERT INTO readings
            (previous_reading, current_reading, units, energy_charge,
             fixed_charge, total_bill, reading_date)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            previous, current, units, energy_charge,
            fixed_charge, total, datetime.now().strftime("%Y-%m-%d %H:%M")
        ))
        conn.commit()
        conn.close()

        flash("Electricity reading added successfully.", "success")
    except (ValueError, KeyError):
        flash("Please enter valid numeric meter readings.", "error")

    return redirect(url_for("index"))


@app.route("/delete/<int:reading_id>", methods=["POST"])
def delete_reading(reading_id):
    conn = sqlite3.connect(DB)
    conn.execute("DELETE FROM readings WHERE id = ?", (reading_id,))
    conn.commit()
    conn.close()
    flash("Reading deleted.", "success")
    return redirect(url_for("index"))


@app.route("/clear", methods=["POST"])
def clear_readings():
    conn = sqlite3.connect(DB)
    conn.execute("DELETE FROM readings")
    conn.commit()
    conn.close()
    flash("All readings cleared.", "success")
    return redirect(url_for("index"))


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
