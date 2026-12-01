"""Human Resource Management System (console version).

This is a standard-library-only rewrite of the supplied HRMS program.
Data is stored in hrms_data.json beside this Python file.

IMPORTANT: Payroll deduction percentages below are classroom/demo assumptions
retained from the original program. They are NOT verified official payroll rates.
Do not use this sample program to calculate real employee compensation.
"""

from __future__ import annotations

import copy
import json
import math
import os
import re
import sys
import tempfile
from datetime import date, datetime
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path
from typing import Any


# -----------------------------------------------------------------------------
# Configuration
# -----------------------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "hrms_data.json"
CENT = Decimal("0.01")

OVERTIME_MULTIPLIER = Decimal("1.25")
SSS_RATE = Decimal("0.045")
PHILHEALTH_RATE = Decimal("0.025")
PAGIBIG_RATE = Decimal("0.02")
PAGIBIG_FIXED_THRESHOLD = Decimal("1000.00")
PAGIBIG_FIXED_AMOUNT = Decimal("100.00")


class HRMSError(Exception):
    """Expected application or validation error shown to the user."""


class DataFileError(HRMSError):
    """The JSON database could not safely be read or written."""


def default_data() -> dict[str, list[dict[str, Any]]]:
    """Return starter records for a first-time installation."""
    return {
        "employees": [
            {
                "emp_id": "EMP-101",
                "first_name": "Maria",
                "middle_name": "Clara",
                "last_name": "Santos",
                "department": "IT Department",
                "position": "Systems Analyst",
                "daily_rate": 1200.0,
                "status": "Active",
            },
            {
                "emp_id": "EMP-102",
                "first_name": "Carlos",
                "middle_name": "Miguel",
                "last_name": "Reyes",
                "department": "Human Resources",
                "position": "HR Officer",
                "daily_rate": 950.0,
                "status": "Active",
            },
        ],
        "attendance": [],
        "leaves": [],
    }


# -----------------------------------------------------------------------------
# Data validation and safe persistence
# -----------------------------------------------------------------------------


def _require_text(record: dict[str, Any], field: str, label: str) -> str:
    value = record.get(field)
    if not isinstance(value, str) or not value.strip():
        raise DataFileError(f"Database record has an invalid {label} field.")
    return value.strip()


def validate_data(data: Any) -> dict[str, list[dict[str, Any]]]:
    """Validate and lightly normalize data while keeping the old JSON format."""
    if not isinstance(data, dict):
        raise DataFileError("The database root must be a JSON object.")

    for key in ("employees", "attendance", "leaves"):
        # Missing collections are safe to initialize; malformed collections are not.
        if key not in data:
            data[key] = []
        if not isinstance(data[key], list):
            raise DataFileError(f"The '{key}' section must contain a list.")

    employee_ids: set[str] = set()
    for index, employee in enumerate(data["employees"], start=1):
        if not isinstance(employee, dict):
            raise DataFileError(f"Employee record #{index} is not a JSON object.")
        emp_id = _require_text(employee, "emp_id", f"employee #{index} ID").upper()
        if emp_id in employee_ids:
            raise DataFileError(f"Duplicate employee ID found in database: {emp_id}.")
        employee_ids.add(emp_id)
        employee["emp_id"] = emp_id
        for field in ("first_name", "last_name", "department", "position"):
            _require_text(employee, field, f"employee #{index} {field}")
        middle_name = employee.get("middle_name", "")
        if middle_name is None:
            middle_name = ""
        if not isinstance(middle_name, str):
            raise DataFileError(f"Employee {emp_id} has an invalid middle name.")
        employee["middle_name"] = middle_name.strip()

        rate = employee.get("daily_rate")
        if isinstance(rate, bool) or not isinstance(rate, (int, float)):
            raise DataFileError(f"Employee {emp_id} has an invalid daily rate.")
        if not math.isfinite(float(rate)) or float(rate) <= 0:
            raise DataFileError(f"Employee {emp_id} must have a positive daily rate.")
        employee["daily_rate"] = float(rate)

        status = _require_text(employee, "status", f"employee {emp_id} status").capitalize()
        if status not in ("Active", "Inactive"):
            raise DataFileError(f"Employee {emp_id} has an unknown status.")
        employee["status"] = status

    attendance_keys: set[tuple[str, str]] = set()
    for index, record in enumerate(data["attendance"], start=1):
        if not isinstance(record, dict):
            raise DataFileError(f"Attendance record #{index} is not a JSON object.")
        record["emp_id"] = _require_text(record, "emp_id", f"attendance #{index} employee ID").upper()
        record["name"] = _require_text(record, "name", f"attendance #{index} name")
        date_text = _require_text(record, "date", f"attendance #{index} date")
        try:
            datetime.strptime(date_text, "%Y-%m-%d")
        except ValueError as exc:
            raise DataFileError(f"Attendance record #{index} has an invalid date.") from exc
        unique_key = (record["emp_id"], date_text)
        if unique_key in attendance_keys:
            raise DataFileError(
                f"Duplicate attendance record found for {record['emp_id']} on {date_text}."
            )
        attendance_keys.add(unique_key)
        hours = record.get("hours_worked")
        if isinstance(hours, bool) or not isinstance(hours, (int, float)):
            raise DataFileError(f"Attendance record #{index} has invalid worked hours.")
        if not math.isfinite(float(hours)) or not 0 <= float(hours) <= 24:
            raise DataFileError(f"Attendance record #{index} has hours outside 0 to 24.")
        record["hours_worked"] = float(hours)
        attendance_status = _require_text(record, "status", f"attendance #{index} status").capitalize()
        if attendance_status not in ("Present", "Undertime", "Overtime", "Absent"):
            raise DataFileError(f"Attendance record #{index} has an unknown status.")
        record["status"] = attendance_status

    leave_ids: set[str] = set()
    for index, leave in enumerate(data["leaves"], start=1):
        if not isinstance(leave, dict):
            raise DataFileError(f"Leave record #{index} is not a JSON object.")
        leave_id = _require_text(leave, "leave_id", f"leave #{index} ID").upper()
        if leave_id in leave_ids:
            raise DataFileError(f"Duplicate leave ID found in database: {leave_id}.")
        leave_ids.add(leave_id)
        leave["leave_id"] = leave_id
        for field in ("emp_id", "name", "leave_type", "reason", "status"):
            _require_text(leave, field, f"leave {leave_id} {field}")
        leave["emp_id"] = leave["emp_id"].upper()
        days = leave.get("days")
        if isinstance(days, bool) or not isinstance(days, int) or days < 1:
            raise DataFileError(f"Leave {leave_id} must have a whole number of days greater than zero.")
        leave_status = leave["status"].capitalize()
        if leave_status not in ("Pending", "Approved", "Rejected"):
            raise DataFileError(f"Leave {leave_id} has an unknown status.")
        leave["status"] = leave_status

    return data


def save_data(data: dict[str, Any]) -> None:
    """Write to a temporary file first, then atomically replace the database."""
    temporary_path: str | None = None
    try:
        DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            newline="\n",
            dir=DATA_FILE.parent,
            prefix=f".{DATA_FILE.name}.",
            suffix=".tmp",
            delete=False,
        ) as temporary_file:
            temporary_path = temporary_file.name
            json.dump(data, temporary_file, indent=4, ensure_ascii=False, allow_nan=False)
            temporary_file.write("\n")
            temporary_file.flush()
            os.fsync(temporary_file.fileno())
        os.replace(temporary_path, DATA_FILE)
        temporary_path = None
    except (OSError, TypeError, ValueError) as exc:
        raise DataFileError(f"Could not save '{DATA_FILE.name}': {exc}") from exc
    finally:
        if temporary_path and os.path.exists(temporary_path):
            try:
                os.remove(temporary_path)
            except OSError:
                pass


def load_data() -> dict[str, list[dict[str, Any]]]:
    """Load existing data; never silently replace a broken database."""
    if not DATA_FILE.exists():
        data = default_data()
        save_data(data)
        return data

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            loaded_data = json.load(file)
    except json.JSONDecodeError as exc:
        raise DataFileError(
            f"'{DATA_FILE.name}' contains invalid JSON (line {exc.lineno}, column {exc.colno}). "
            "The original file was not overwritten. Make a backup and repair the file before continuing."
        ) from exc
    except OSError as exc:
        raise DataFileError(f"Could not read '{DATA_FILE.name}': {exc}") from exc

    return validate_data(loaded_data)


def commit_changes(
    current_data: dict[str, Any], new_data: dict[str, Any]
) -> None:
    """Save a candidate copy before replacing the live in-memory records."""
    validate_data(new_data)
    save_data(new_data)
    current_data.clear()
    current_data.update(new_data)


# -----------------------------------------------------------------------------
# General display and input helpers
# -----------------------------------------------------------------------------


def clear_screen() -> None:
    """Avoid repeated shell launches, which can cause flicker and delays."""
    print("\n\n" + "=" * 88 + "\n")


def pause() -> None:
    try:
        input("\n  Press Enter to continue...")
    except EOFError:
        raise


def print_banner(title: str, subtitle: str = "") -> None:
    width = 88
    print("  ╔" + "═" * width + "╗")
    print("  ║" + title[:width].center(width) + "║")
    if subtitle:
        print("  ║" + subtitle[:width].center(width) + "║")
    print("  ╚" + "═" * width + "╝")


def print_section(title: str) -> None:
    print(f"\n  --- {title} " + "-" * max(3, 72 - len(title)))


def print_error(message: Any) -> None:
    print(f"\n  [ERROR] {message}")


def print_success(message: str) -> None:
    print(f"\n  [SUCCESS] {message}")


def print_table(headers: list[str], rows: list[list[Any]], max_width: int = 28) -> None:
    """Print a readable table and prevent long user-entered text breaking it."""
    rendered_rows: list[list[str]] = []
    for row in rows:
        rendered = []
        for value in row:
            text = str(value)
            if len(text) > max_width:
                text = text[: max_width - 1] + "…"
            rendered.append(text)
        rendered_rows.append(rendered)

    widths = [len(str(header)) for header in headers]
    for row in rendered_rows:
        for index, value in enumerate(row):
            widths[index] = min(max_width, max(widths[index], len(value)))

    def border(left: str, middle: str, right: str) -> str:
        return left + middle.join("─" * (width + 2) for width in widths) + right

    print("  " + border("┌", "┬", "┐"))
    print("  │ " + " │ ".join(str(header).ljust(widths[i]) for i, header in enumerate(headers)) + " │")
    print("  " + border("├", "┼", "┤"))
    for row in rendered_rows:
        padded = [row[i].ljust(widths[i]) for i in range(len(headers))]
        print("  │ " + " │ ".join(padded) + " │")
    print("  " + border("└", "┴", "┘"))


def ask_text(prompt: str, required: bool = True) -> str:
    value = input(prompt).strip()
    if required and not value:
        raise HRMSError("This field is required and cannot be blank.")
    return value


def parse_decimal(raw_value: str, label: str) -> Decimal:
    cleaned = raw_value.strip().replace("₱", "").replace(",", "")
    try:
        value = Decimal(cleaned)
    except InvalidOperation as exc:
        raise HRMSError(f"{label} must be a valid number.") from exc
    if not value.is_finite():
        raise HRMSError(f"{label} must be a finite number.")
    return value


def ask_positive_rate(prompt: str) -> Decimal:
    value = parse_decimal(ask_text(prompt), "Daily rate")
    if value <= 0:
        raise HRMSError("Daily rate must be greater than ₱0.00.")
    return value


def ask_hours(prompt: str) -> Decimal:
    value = parse_decimal(ask_text(prompt), "Hours worked")
    if value < 0 or value > 24:
        raise HRMSError("Hours worked must be between 0 and 24.")
    return value


def ask_date(prompt: str, default_today: bool = True) -> str:
    today_text = date.today().isoformat()
    raw_value = input(f"{prompt} [{today_text}]: ").strip()
    value = raw_value or (today_text if default_today else "")
    try:
        datetime.strptime(value, "%Y-%m-%d")
    except ValueError as exc:
        raise HRMSError("Date must use YYYY-MM-DD format and be a valid calendar date.") from exc
    return value


def ask_payroll_month() -> str:
    current_month = date.today().strftime("%Y-%m")
    value = input(f"  Payroll month (YYYY-MM) [{current_month}]: ").strip() or current_month
    try:
        datetime.strptime(value, "%Y-%m")
    except ValueError as exc:
        raise HRMSError("Payroll month must use YYYY-MM format, for example 2026-11.") from exc
    return value


def money(value: Decimal | float | int) -> Decimal:
    return Decimal(str(value)).quantize(CENT, rounding=ROUND_HALF_UP)


def format_peso(amount: Decimal | float | int) -> str:
    return f"₱{money(amount):,.2f}"


def format_full_name(employee: dict[str, Any]) -> str:
    first = employee["first_name"].strip()
    middle = employee.get("middle_name", "").strip()
    last = employee["last_name"].strip()
    return f"{first} {middle} {last}" if middle else f"{first} {last}"


def find_employee(data: dict[str, Any], emp_id: str) -> dict[str, Any] | None:
    target = emp_id.strip().upper()
    return next((emp for emp in data["employees"] if emp["emp_id"].upper() == target), None)


def require_employee(data: dict[str, Any], emp_id: str) -> dict[str, Any]:
    employee = find_employee(data, emp_id)
    if employee is None:
        raise HRMSError(f"Employee ID '{emp_id}' was not found.")
    return employee


def next_leave_id(data: dict[str, Any]) -> str:
    highest_number = 100
    for leave in data["leaves"]:
        match = re.fullmatch(r"LV-(\d+)", leave["leave_id"].upper())
        if match:
            highest_number = max(highest_number, int(match.group(1)))
    return f"LV-{highest_number + 1}"


def run_action(action: Any, *args: Any) -> None:
    try:
        action(*args)
    except (HRMSError, ValueError, OSError) as exc:
        print_error(exc)
    pause()


# -----------------------------------------------------------------------------
# Module 1: Employee management
# -----------------------------------------------------------------------------


def add_employee(data: dict[str, Any]) -> None:
    clear_screen()
    print_banner("HUMAN RESOURCE MANAGEMENT SYSTEM", "EMPLOYEE REGISTRATION")
    print_section("NEW EMPLOYEE DETAILS")

    emp_id = ask_text("  Employee ID (example: EMP-103): ").upper()
    if find_employee(data, emp_id):
        raise HRMSError(f"Employee ID '{emp_id}' is already in use.")

    first_name = ask_text("  First name: ")
    middle_name = ask_text("  Middle name (press Enter to skip): ", required=False)
    last_name = ask_text("  Last name: ")
    department = ask_text("  Department: ")
    position = ask_text("  Job position: ")
    daily_rate = ask_positive_rate("  Daily rate (PHP): ")

    employee = {
        "emp_id": emp_id,
        "first_name": first_name,
        "middle_name": middle_name,
        "last_name": last_name,
        "department": department,
        "position": position,
        "daily_rate": float(daily_rate),
        "status": "Active",
    }

    candidate = copy.deepcopy(data)
    candidate["employees"].append(employee)
    commit_changes(data, candidate)
    print_success(f"{format_full_name(employee)} ({emp_id}) was registered at {format_peso(daily_rate)}/day.")


def view_employees(data: dict[str, Any]) -> None:
    clear_screen()
    print_banner("HUMAN RESOURCE MANAGEMENT SYSTEM", "EMPLOYEE DIRECTORY")
    if not data["employees"]:
        print("\n  No employee records are available.")
        return

    rows = [
        [
            employee["emp_id"],
            format_full_name(employee),
            employee["department"],
            employee["position"],
            format_peso(employee["daily_rate"]),
            employee["status"],
        ]
        for employee in data["employees"]
    ]
    print_table(["EMPLOYEE ID", "FULL NAME", "DEPARTMENT", "POSITION", "DAILY RATE", "STATUS"], rows)
    print(f"\n  Total employees: {len(data['employees'])}")


def search_employee(data: dict[str, Any]) -> None:
    clear_screen()
    print_banner("HUMAN RESOURCE MANAGEMENT SYSTEM", "EMPLOYEE SEARCH")
    keyword = ask_text("  Search employee ID or name: ").casefold()

    matches = []
    for employee in data["employees"]:
        searchable = " ".join(
            [
                employee["emp_id"],
                employee["first_name"],
                employee.get("middle_name", ""),
                employee["last_name"],
                format_full_name(employee),
            ]
        ).casefold()
        if keyword in searchable:
            matches.append(employee)

    if not matches:
        print(f"\n  No employee matched '{keyword}'.")
        return

    rows = [
        [emp["emp_id"], format_full_name(emp), emp["department"], emp["position"], format_peso(emp["daily_rate"]), emp["status"]]
        for emp in matches
    ]
    print_table(["EMPLOYEE ID", "FULL NAME", "DEPARTMENT", "POSITION", "DAILY RATE", "STATUS"], rows)


def update_employee(data: dict[str, Any]) -> None:
    clear_screen()
    print_banner("HUMAN RESOURCE MANAGEMENT SYSTEM", "UPDATE EMPLOYEE PROFILE")
    emp_id = ask_text("  Employee ID to update: ").upper()
    employee = require_employee(data, emp_id)

    print(f"\n  Editing: {format_full_name(employee)} ({employee['emp_id']})")
    print("  Press Enter to keep a value. Enter '-' for middle name to clear it.\n")

    # Collect and validate every new value before changing any record.
    updates: dict[str, Any] = {}
    prompts = [
        ("first_name", "First name", employee["first_name"]),
        ("last_name", "Last name", employee["last_name"]),
        ("department", "Department", employee["department"]),
        ("position", "Position", employee["position"]),
    ]
    for field, label, current in prompts:
        value = input(f"  {label} [{current}]: ").strip()
        if value:
            updates[field] = value

    middle = input(f"  Middle name [{employee.get('middle_name', '')}]: ").strip()
    if middle == "-":
        updates["middle_name"] = ""
    elif middle:
        updates["middle_name"] = middle

    raw_rate = input(f"  Daily rate [{format_peso(employee['daily_rate'])}]: ").strip()
    if raw_rate:
        rate = parse_decimal(raw_rate, "Daily rate")
        if rate <= 0:
            raise HRMSError("Daily rate must be greater than ₱0.00.")
        updates["daily_rate"] = float(rate)

    raw_status = input(f"  Status (Active/Inactive) [{employee['status']}]: ").strip()
    if raw_status:
        status = raw_status.capitalize()
        if status not in ("Active", "Inactive"):
            raise HRMSError("Status must be Active or Inactive.")
        updates["status"] = status

    if not updates:
        print("\n  No changes were made.")
        return

    candidate = copy.deepcopy(data)
    target = find_employee(candidate, emp_id)
    assert target is not None
    target.update(updates)
    commit_changes(data, candidate)
    print_success(f"Employee profile for {format_full_name(target)} has been updated.")


def delete_employee(data: dict[str, Any]) -> None:
    clear_screen()
    print_banner("HUMAN RESOURCE MANAGEMENT SYSTEM", "REMOVE EMPLOYEE")
    emp_id = ask_text("  Employee ID to remove: ").upper()
    employee = require_employee(data, emp_id)
    full_name = format_full_name(employee)

    confirmation = input(f"  Type DELETE to remove {full_name} ({emp_id}): ").strip()
    if confirmation != "DELETE":
        print("\n  Deletion cancelled. No changes were made.")
        return

    candidate = copy.deepcopy(data)
    candidate["employees"] = [emp for emp in candidate["employees"] if emp["emp_id"] != emp_id]
    commit_changes(data, candidate)
    print_success(f"Employee {full_name} was removed. Existing attendance and leave history was retained.")


def employee_menu(data: dict[str, Any]) -> None:
    while True:
        clear_screen()
        print_banner("HUMAN RESOURCE MANAGEMENT SYSTEM", "MODULE 1: EMPLOYEE MANAGEMENT")
        print("  [1] Register new employee")
        print("  [2] View employee directory")
        print("  [3] Search employee records")
        print("  [4] Update employee information")
        print("  [5] Remove employee record")
        print("  [6] Return to main dashboard")
        choice = input("\n  Select [1-6]: ").strip()

        actions = {
            "1": add_employee,
            "2": view_employees,
            "3": search_employee,
            "4": update_employee,
            "5": delete_employee,
        }
        if choice == "6":
            return
        if choice in actions:
            run_action(actions[choice], data)
        else:
            print_error("Enter a number from 1 to 6.")
            pause()


# -----------------------------------------------------------------------------
# Module 2: Attendance tracking
# -----------------------------------------------------------------------------


def record_attendance(data: dict[str, Any]) -> None:
    clear_screen()
    print_banner("HUMAN RESOURCE MANAGEMENT SYSTEM", "DAILY ATTENDANCE RECORD")
    emp_id = ask_text("  Employee ID: ").upper()
    employee = require_employee(data, emp_id)
    if employee["status"] != "Active":
        raise HRMSError(f"Attendance cannot be recorded because {format_full_name(employee)} is inactive.")

    attendance_date = ask_date("  Attendance date (YYYY-MM-DD)")
    duplicate = any(
        item["emp_id"].upper() == employee["emp_id"] and item["date"] == attendance_date
        for item in data["attendance"]
    )
    if duplicate:
        raise HRMSError(f"Attendance for {employee['emp_id']} on {attendance_date} already exists.")

    hours = ask_hours("  Hours worked (0-24): ")
    if hours > 8:
        status = "Overtime"
    elif hours == 8:
        status = "Present"
    elif hours > 0:
        status = "Undertime"
    else:
        status = "Absent"

    attendance = {
        "emp_id": employee["emp_id"],
        "name": format_full_name(employee),
        "date": attendance_date,
        "hours_worked": float(hours),
        "status": status,
    }
    candidate = copy.deepcopy(data)
    candidate["attendance"].append(attendance)
    commit_changes(data, candidate)
    print_success(f"Recorded {hours:g} hour(s), status: {status}, for {format_full_name(employee)}.")


def view_attendance(data: dict[str, Any]) -> None:
    clear_screen()
    print_banner("HUMAN RESOURCE MANAGEMENT SYSTEM", "ATTENDANCE RECORDS")
    filter_id = input("  Filter by employee ID (Enter for all): ").strip().upper()
    records = [
        record for record in data["attendance"]
        if not filter_id or record["emp_id"].upper() == filter_id
    ]
    if not records:
        print("\n  No matching attendance records were found.")
        return

    records.sort(key=lambda record: (record["date"], record["emp_id"]))
    rows = [
        [record["date"], record["emp_id"], record["name"], f"{record['hours_worked']:g}", record["status"]]
        for record in records
    ]
    print_table(["DATE", "EMPLOYEE ID", "EMPLOYEE NAME", "HOURS", "STATUS"], rows)
    print(f"\n  Records displayed: {len(records)}")


def attendance_menu(data: dict[str, Any]) -> None:
    while True:
        clear_screen()
        print_banner("HUMAN RESOURCE MANAGEMENT SYSTEM", "MODULE 2: ATTENDANCE TRACKING")
        print("  [1] Record daily attendance")
        print("  [2] View attendance records")
        print("  [3] Return to main dashboard")
        choice = input("\n  Select [1-3]: ").strip()
        if choice == "1":
            run_action(record_attendance, data)
        elif choice == "2":
            run_action(view_attendance, data)
        elif choice == "3":
            return
        else:
            print_error("Enter a number from 1 to 3.")
            pause()


# -----------------------------------------------------------------------------
# Module 3: Leave administration
# -----------------------------------------------------------------------------


def file_leave(data: dict[str, Any]) -> None:
    clear_screen()
    print_banner("HUMAN RESOURCE MANAGEMENT SYSTEM", "EMPLOYEE LEAVE APPLICATION")
    emp_id = ask_text("  Employee ID: ").upper()
    employee = require_employee(data, emp_id)
    if employee["status"] != "Active":
        raise HRMSError(f"Leave application is not allowed for inactive employee {emp_id}.")

    print("\n  Leave categories")
    print("  [1] Sick Leave")
    print("  [2] Vacation Leave")
    print("  [3] Emergency Leave")
    category = input("  Select [1-3]: ").strip()
    leave_types = {"1": "Sick Leave", "2": "Vacation Leave", "3": "Emergency Leave"}
    if category not in leave_types:
        raise HRMSError("Select a valid leave category from 1 to 3.")

    raw_days = ask_text("  Number of leave days: ")
    try:
        days = int(raw_days)
    except ValueError as exc:
        raise HRMSError("Leave days must be a whole number.") from exc
    if days < 1:
        raise HRMSError("Leave duration must be at least one day.")
    reason = ask_text("  Reason: ")

    candidate = copy.deepcopy(data)
    leave_id = next_leave_id(candidate)
    candidate["leaves"].append(
        {
            "leave_id": leave_id,
            "emp_id": employee["emp_id"],
            "name": format_full_name(employee),
            "leave_type": leave_types[category],
            "days": days,
            "reason": reason,
            "status": "Pending",
        }
    )
    commit_changes(data, candidate)
    print_success(f"Leave request {leave_id} was submitted. Current status: Pending.")


def process_leave(data: dict[str, Any]) -> None:
    clear_screen()
    print_banner("HUMAN RESOURCE MANAGEMENT SYSTEM", "LEAVE APPROVAL")
    pending = [leave for leave in data["leaves"] if leave["status"] == "Pending"]
    if not pending:
        print("\n  There are no pending leave requests.")
        return

    rows = [
        [leave["leave_id"], leave["emp_id"], leave["name"], leave["leave_type"], leave["days"], leave["reason"]]
        for leave in pending
    ]
    print_table(["LEAVE ID", "EMPLOYEE ID", "EMPLOYEE", "TYPE", "DAYS", "REASON"], rows)

    leave_id = ask_text("\n  Leave ID to review: ").upper()
    selected = next((item for item in pending if item["leave_id"].upper() == leave_id), None)
    if selected is None:
        raise HRMSError(f"Pending leave request '{leave_id}' was not found.")

    decision = input("  [1] Approve  [2] Reject: ").strip()
    statuses = {"1": "Approved", "2": "Rejected"}
    if decision not in statuses:
        raise HRMSError("Enter 1 to approve or 2 to reject.")

    candidate = copy.deepcopy(data)
    target = next(item for item in candidate["leaves"] if item["leave_id"] == leave_id)
    target["status"] = statuses[decision]
    commit_changes(data, candidate)
    print_success(f"Leave request {leave_id} has been {statuses[decision].lower()}.")


def view_leaves(data: dict[str, Any]) -> None:
    clear_screen()
    print_banner("HUMAN RESOURCE MANAGEMENT SYSTEM", "LEAVE APPLICATION REGISTRY")
    if not data["leaves"]:
        print("\n  No leave applications have been submitted.")
        return

    rows = [
        [leave["leave_id"], leave["emp_id"], leave["name"], leave["leave_type"], leave["days"], leave["status"]]
        for leave in data["leaves"]
    ]
    print_table(["LEAVE ID", "EMPLOYEE ID", "EMPLOYEE", "CATEGORY", "DAYS", "STATUS"], rows)


def leave_menu(data: dict[str, Any]) -> None:
    while True:
        clear_screen()
        print_banner("HUMAN RESOURCE MANAGEMENT SYSTEM", "MODULE 3: LEAVE ADMINISTRATION")
        print("  [1] Submit leave application")
        print("  [2] Approve or reject pending requests")
        print("  [3] View all leave applications")
        print("  [4] Return to main dashboard")
        choice = input("\n  Select [1-4]: ").strip()
        actions = {"1": file_leave, "2": process_leave, "3": view_leaves}
        if choice == "4":
            return
        if choice in actions:
            run_action(actions[choice], data)
        else:
            print_error("Enter a number from 1 to 4.")
            pause()


# -----------------------------------------------------------------------------
# Module 4: Payroll and compensation
# -----------------------------------------------------------------------------


def compute_payroll(
    data: dict[str, Any], employee: dict[str, Any], payroll_month: str
) -> dict[str, Any]:
    """Calculate the demo payroll for one employee and one YYYY-MM period."""
    regular_hours = Decimal("0")
    overtime_hours = Decimal("0")
    days_worked = 0

    for record in data["attendance"]:
        if record["emp_id"].upper() != employee["emp_id"].upper():
            continue
        if not record["date"].startswith(payroll_month + "-"):
            continue

        hours = Decimal(str(record["hours_worked"]))
        if hours > 0:
            days_worked += 1
        regular_hours += min(hours, Decimal("8"))
        overtime_hours += max(hours - Decimal("8"), Decimal("0"))

    daily_rate = Decimal(str(employee["daily_rate"]))
    hourly_rate = daily_rate / Decimal("8")
    basic_pay = money(regular_hours * hourly_rate)
    overtime_pay = money(overtime_hours * hourly_rate * OVERTIME_MULTIPLIER)
    gross_pay = money(basic_pay + overtime_pay)

    if gross_pay > 0:
        sss = money(gross_pay * SSS_RATE)
        philhealth = money(gross_pay * PHILHEALTH_RATE)
        if gross_pay >= PAGIBIG_FIXED_THRESHOLD:
            pagibig = PAGIBIG_FIXED_AMOUNT
        else:
            pagibig = money(gross_pay * PAGIBIG_RATE)
    else:
        sss = Decimal("0.00")
        philhealth = Decimal("0.00")
        pagibig = Decimal("0.00")

    total_deductions = money(sss + philhealth + pagibig)
    net_pay = money(gross_pay - total_deductions)

    return {
        "days_worked": days_worked,
        "regular_hours": regular_hours,
        "overtime_hours": overtime_hours,
        "basic_pay": basic_pay,
        "overtime_pay": overtime_pay,
        "gross_pay": gross_pay,
        "sss": sss,
        "philhealth": philhealth,
        "pagibig": pagibig,
        "total_deductions": total_deductions,
        "net_pay": net_pay,
    }


def generate_payslip(data: dict[str, Any]) -> None:
    clear_screen()
    print_banner("HUMAN RESOURCE MANAGEMENT SYSTEM", "EMPLOYEE PAYSLIP")
    emp_id = ask_text("  Employee ID: ").upper()
    employee = require_employee(data, emp_id)
    payroll_month = ask_payroll_month()
    pay = compute_payroll(data, employee, payroll_month)

    print("\n  " + "=" * 72)
    print("  " + "EMPLOYEE PAYSLIP".center(72))
    print("  " + "=" * 72)
    print(f"  Payroll month       : {payroll_month}")
    print(f"  Employee ID         : {employee['emp_id']}")
    print(f"  Employee name       : {format_full_name(employee)}")
    print(f"  Department          : {employee['department']}")
    print(f"  Position            : {employee['position']}")
    print(f"  Daily rate          : {format_peso(employee['daily_rate'])}")
    print("  " + "-" * 72)
    print(f"  Days worked         : {pay['days_worked']}")
    print(f"  Regular hours       : {pay['regular_hours']:g}")
    print(f"  Overtime hours      : {pay['overtime_hours']:g}")
    print("  " + "-" * 72)
    print(f"  Basic pay           : {format_peso(pay['basic_pay'])}")
    print(f"  Overtime pay        : {format_peso(pay['overtime_pay'])}")
    print(f"  GROSS PAY           : {format_peso(pay['gross_pay'])}")
    print("  " + "-" * 72)
    print(f"  SSS (demo 4.5%)     : {format_peso(pay['sss'])}")
    print(f"  PhilHealth (demo 2.5%): {format_peso(pay['philhealth'])}")
    print(f"  Pag-IBIG (demo)     : {format_peso(pay['pagibig'])}")
    print(f"  TOTAL DEDUCTIONS    : {format_peso(pay['total_deductions'])}")
    print("  " + "=" * 72)
    print(f"  NET PAY             : {format_peso(pay['net_pay'])}")
    print("  " + "=" * 72)
    print("\n  NOTE: Deductions are demonstration assumptions, not official payroll rates.")


def payroll_summary(data: dict[str, Any]) -> None:
    clear_screen()
    print_banner("HUMAN RESOURCE MANAGEMENT SYSTEM", "MONTHLY PAYROLL SUMMARY")
    payroll_month = ask_payroll_month()
    if not data["employees"]:
        print("\n  No employee records are available.")
        return

    rows: list[list[Any]] = []
    total_gross = Decimal("0.00")
    total_deductions = Decimal("0.00")
    total_net = Decimal("0.00")

    for employee in data["employees"]:
        pay = compute_payroll(data, employee, payroll_month)
        total_gross += pay["gross_pay"]
        total_deductions += pay["total_deductions"]
        total_net += pay["net_pay"]
        rows.append(
            [
                employee["emp_id"],
                format_full_name(employee),
                pay["days_worked"],
                format_peso(pay["gross_pay"]),
                format_peso(pay["total_deductions"]),
                format_peso(pay["net_pay"]),
            ]
        )

    print(f"\n  Payroll period: {payroll_month}\n")
    print_table(["EMPLOYEE ID", "EMPLOYEE", "DAYS", "GROSS PAY", "DEDUCTIONS", "NET PAY"], rows)
    print(f"\n  Total gross pay : {format_peso(total_gross)}")
    print(f"  Total deductions: {format_peso(total_deductions)}")
    print(f"  Total net pay   : {format_peso(total_net)}")
    print("\n  NOTE: Deductions are demonstration assumptions, not official payroll rates.")


def payroll_menu(data: dict[str, Any]) -> None:
    while True:
        clear_screen()
        print_banner("HUMAN RESOURCE MANAGEMENT SYSTEM", "MODULE 4: PAYROLL & COMPENSATION")
        print("  [1] Generate individual payslip")
        print("  [2] View monthly payroll summary")
        print("  [3] Return to main dashboard")
        choice = input("\n  Select [1-3]: ").strip()
        if choice == "1":
            run_action(generate_payslip, data)
        elif choice == "2":
            run_action(payroll_summary, data)
        elif choice == "3":
            return
        else:
            print_error("Enter a number from 1 to 3.")
            pause()


# -----------------------------------------------------------------------------
# Main dashboard
# -----------------------------------------------------------------------------


def main() -> int:
    try:
        data = load_data()
    except HRMSError as exc:
        print_error(exc)
        print("\n  The system stopped to protect the existing database.")
        return 1

    while True:
        clear_screen()
        today_display = date.today().strftime("%B %d, %Y")
        print_banner("HUMAN RESOURCE MANAGEMENT SYSTEM", f"MAIN DASHBOARD | {today_display}")
        print(f"  Registered employees : {len(data['employees'])}")
        print(f"  Attendance records   : {len(data['attendance'])}")
        print(f"  Leave applications   : {len(data['leaves'])}")
        print("\n  [1] Employee Management")
        print("  [2] Attendance Tracking")
        print("  [3] Leave Administration")
        print("  [4] Payroll & Compensation")
        print("  [5] Save and Exit")

        try:
            choice = input("\n  Select a module [1-5]: ").strip()
        except EOFError:
            print("\n\n  Input stream closed. Exiting; completed changes were already saved.")
            return 0

        if choice == "1":
            employee_menu(data)
        elif choice == "2":
            attendance_menu(data)
        elif choice == "3":
            leave_menu(data)
        elif choice == "4":
            payroll_menu(data)
        elif choice == "5":
            try:
                save_data(data)
            except HRMSError as exc:
                print_error(exc)
                pause()
                continue
            print_success(f"All records are saved in {DATA_FILE.name}. Goodbye!")
            return 0
        else:
            print_error("Invalid menu option. Enter a number from 1 to 5.")
            pause()


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        print("\n\n  System interrupted. All completed changes were already saved.")
        raise SystemExit(130)
    except EOFError:
        print("\n\n  Input stream closed. Exiting.")
        raise SystemExit(0)
