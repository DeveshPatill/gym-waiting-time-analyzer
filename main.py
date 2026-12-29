"""
Gym Equipment Waiting-Time Analyzer

Reads real observations from data.csv and summarizes waiting times.
Run:
    python main.py
    python main.py path/to/data.csv
"""

import csv
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from statistics import mean, median


def calculate_wait_minutes(start_time, end_time):
    """Calculate elapsed minutes between two HH:MM times."""
    start = datetime.strptime(start_time.strip(), "%H:%M")
    end = datetime.strptime(end_time.strip(), "%H:%M")

    # Handle a wait that crosses midnight.
    if end < start:
        from datetime import timedelta
        end += timedelta(days=1)

    return int((end - start).total_seconds() // 60)


def load_observations(csv_path):
    """Read and validate observations from the CSV file."""
    observations = []

    with csv_path.open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        required_columns = {
            "date", "machine", "start_time", "end_time", "people_waiting"
        }
        if not reader.fieldnames or not required_columns.issubset(reader.fieldnames):
            missing = required_columns - set(reader.fieldnames or [])
            raise ValueError(
                "CSV is missing required column(s): " + ", ".join(sorted(missing))
            )

        for row_number, row in enumerate(reader, start=2):
            try:
                date_value = datetime.strptime(row["date"].strip(), "%Y-%m-%d").date()
                machine = row["machine"].strip()
                start_time = row["start_time"].strip()
                end_time = row["end_time"].strip()
                people_waiting = int(row["people_waiting"])

                if not machine:
                    raise ValueError("machine name is blank")
                if people_waiting < 0:
                    raise ValueError("people_waiting cannot be negative")

                wait_minutes = calculate_wait_minutes(start_time, end_time)

                if wait_minutes < 0:
                    raise ValueError("waiting time cannot be negative")

                observations.append({
                    "date": date_value,
                    "machine": machine,
                    "start_time": start_time,
                    "end_time": end_time,
                    "people_waiting": people_waiting,
                    "wait_minutes": wait_minutes,
                })

            except (ValueError, TypeError, KeyError) as error:
                print(f"Skipping CSV row {row_number}: {error}")

    return observations


def print_report(observations):
    """Display overall and machine-by-machine waiting-time results."""
    if not observations:
        print("No valid observations were found in the CSV file.")
        return

    all_waits = [item["wait_minutes"] for item in observations]
    machine_data = defaultdict(list)

    for item in observations:
        machine_data[item["machine"]].append(item)

    print("\n" + "=" * 58)
    print("          GYM EQUIPMENT WAITING-TIME REPORT")
    print("=" * 58)

    print(f"Total valid observations : {len(observations)}")
    print(f"Different machines       : {len(machine_data)}")
    print(f"Average waiting time     : {mean(all_waits):.2f} minutes")
    print(f"Median waiting time      : {median(all_waits):.1f} minutes")
    print(f"Shortest recorded wait   : {min(all_waits)} minutes")
    print(f"Longest recorded wait    : {max(all_waits)} minutes")

    longest_wait = max(observations, key=lambda item: item["wait_minutes"])
    print("\nLongest individual wait:")
    print(
        f"  {longest_wait['machine']} on {longest_wait['date']} "
        f"({longest_wait['wait_minutes']} minutes)"
    )

    print("\nWAITING TIME BY MACHINE")
    print("-" * 58)
    print(f"{'Machine':30} {'Count':>6} {'Average':>10} {'Max':>7}")
    print("-" * 58)

    machine_summaries = []
    for machine, records in machine_data.items():
        waits = [record["wait_minutes"] for record in records]
        average_wait = mean(waits)
        maximum_wait = max(waits)
        machine_summaries.append((machine, len(records), average_wait, maximum_wait))

    machine_summaries.sort(key=lambda item: item[2], reverse=True)

    for machine, count, average_wait, maximum_wait in machine_summaries:
        print(f"{machine[:30]:30} {count:>6} {average_wait:>9.1f}m {maximum_wait:>6}m")

    print("\nSIMPLE SUGGESTION")
    print("-" * 58)
    highest_average = machine_summaries[0]
    print(
        f"Review availability and sharing of '{highest_average[0]}'. "
        f"It has the highest average in this dataset "
        f"({highest_average[2]:.1f} minutes)."
    )

    highest_queue = max(observations, key=lambda item: item["people_waiting"])
    print(
        f"The largest observed queue was {highest_queue['people_waiting']} "
        f"people for '{highest_queue['machine']}' on {highest_queue['date']}."
    )

    print("\nLIMITATIONS")
    print("-" * 58)
    print(
        "This report describes only the observations in this CSV. "
        "It does not prove the gym's busiest time for every day."
    )
    print(
        "If a machine has only one observation, its average is based on "
        "that single record. Collect more observations on different days "
        "before making staffing or equipment-purchase decisions."
    )
    print("=" * 58)


def main():
    default_csv = Path(__file__).with_name("data.csv")
    csv_path = Path(sys.argv[1]) if len(sys.argv) > 1 else default_csv

    if not csv_path.exists():
        print(f"Could not find the CSV file: {csv_path}")
        print("Place data.csv in the same folder as main.py or pass its path.")
        sys.exit(1)

    try:
        observations = load_observations(csv_path)
        print_report(observations)
    except (OSError, csv.Error, ValueError) as error:
        print(f"Could not process the CSV file: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()
