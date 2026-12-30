"""Generate synthetic workforce data for 2026 using only the standard library."""

import csv
from calendar import monthrange
from datetime import date, timedelta
from pathlib import Path
from random import Random

DATA = Path(__file__).resolve().parents[1] / "data"
START = date(2026, 1, 1)
END = date(2026, 12, 31)
DEPARTMENTS = {
    "Operations": 30, "Sales": 22, "Technology": 15, "Customer Service": 12,
    "Finance": 8, "Marketing": 7, "Human Resources": 6,
}


def write_csv(filename, rows):
    path = DATA / filename
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def generate():
    rng = Random(2027)
    employees = []
    attendance = []
    summary = []
    departures = set(rng.sample(range(1, 421), 55))
    departures.update(rng.sample(range(421, 501), 5))
    for i in range(1, 501):
        if i <= 420:
            hire = START - timedelta(days=rng.randint(1, 3650))
        else:
            hire = START + timedelta(days=rng.randint(0, 330))
        exit_date = None
        if i in departures:
            earliest = max(START, hire + timedelta(days=30))
            exit_date = earliest + timedelta(days=rng.randint(0, (END - earliest).days))
        level = rng.choices(["Staff", "Senior", "Supervisor", "Manager"], [55, 25, 14, 6])[0]
        base = {"Staff": 60, "Senior": 90, "Supervisor": 130, "Manager": 200}[level]
        employees.append(dict(
            employee_id=f"EMP{i:04d}",
            department=rng.choices(list(DEPARTMENTS), list(DEPARTMENTS.values()))[0],
            city=rng.choice(["Jakarta", "Bandung", "Surabaya", "Medan", "Makassar"]),
            job_level=level,
            employment_type="Kontrak" if level == "Staff" and rng.random() < 0.35 else "Tetap",
            monthly_salary_idr=rng.randint(base, base * 14 // 10) * 100_000,
            hire_date=hire,
            exit_date=exit_date,
            exit_reason=rng.choice(["Mengundurkan diri", "PHK"]) if exit_date else None,
        ))

    for month in range(1, 13):
        first = date(2026, month, 1)
        last = date(2026, month, monthrange(2026, month)[1])
        weekdays = [date(2026, month, d) for d in range(1, last.day + 1)
                    if date(2026, month, d).weekday() < 5]
        for dept in DEPARTMENTS:
            opening = hires = exits = closing = 0
            for emp in employees:
                if emp["department"] != dept:
                    continue
                start = emp["hire_date"]
                stop = emp["exit_date"] or date.max
                opening += start < first <= stop
                hires += first <= start <= last
                exits += first <= stop <= last
                closing += start <= last < stop
                days = sum(start <= day <= stop for day in weekdays)
                if not days:
                    continue
                leave = min(days, rng.choices([0, 1, 2, 3], [55, 25, 15, 5])[0])
                sick = min(days - leave, rng.choices([0, 1, 2], [88, 9, 3])[0])
                present = days - leave - sick
                attendance.append(dict(
                    month=first, employee_id=emp["employee_id"], scheduled_days=days,
                    present_days=present, leave_days=leave, sick_days=sick,
                    overtime_hours=rng.randint(0, min(24, 2 * present)),
                ))
            assert opening + hires - exits == closing
            summary.append(dict(month=first, department=dept, opening_headcount=opening,
                                hires=hires, exits=exits, closing_headcount=closing))

    write_csv("raw/employees.csv", employees)
    write_csv("raw/monthly_attendance.csv", attendance)
    write_csv("processed/monthly_headcount.csv", summary)


if __name__ == "__main__":
    generate()
