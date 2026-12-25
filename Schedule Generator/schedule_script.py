import calendar
import datetime
import csv
import os

# ============================================================
#  FIND MOST RECENT schedule_YYYY_MM.csv
# ============================================================
def get_latest_schedule_file():
    files = [f for f in os.listdir() if f.startswith("schedule_") and f.endswith(".csv")]
    if not files:
        return None

    # Extract YYYY_MM and sort newest first
    def extract_date(fname):
        try:
            parts = fname.replace("schedule_", "").replace(".csv", "").split("_")
            return int(parts[0]), int(parts[1])
        except:
            return (0, 0)

    files.sort(key=lambda f: extract_date(f), reverse=True)
    return files[0]


# ============================================================
#  PARSE CSV INTO EVENT OBJECTS
# ============================================================
def load_events(csv_file):
    saturday = []
    sunday = []

    with open(csv_file, "r", newline="") as f:
        reader = csv.reader(f)
        next(reader)  # skip header

        for row in reader:
            if len(row) < 7:
                continue

            date, day, time, event, location, poc, attendees = row

            # Convert "HHMM-HHMM" → integer start time HHMM
            start = int(time[:2] + time[3:5])

            event_obj = {
                "date": date,
                "day": day,
                "time": time,
                "event": event,
                "location": location,
                "poc": poc,
                "attendees": attendees,
                "start": start
            }

            if day == "Saturday":
                saturday.append(event_obj)
            elif day == "Sunday":
                sunday.append(event_obj)

    return saturday, sunday


# ============================================================
#  SORT EVENTS BY START TIME
# ============================================================
def sort_events(events):
    return sorted(events, key=lambda e: e["start"])


# ============================================================
#  BUILD SCHEDULE BLOCK FOR A SINGLE DAY
# ============================================================
def build_day(events):
    before_lunch = []
    after_lunch = []

    for e in events:
        if e["start"] < 1100:
            before_lunch.append(e)
        else:
            after_lunch.append(e)

    return before_lunch, after_lunch


# ============================================================
#  FORMAT A DAY'S OUTPUT AS TEXT
# ============================================================
def format_day(date, day_name, before_lunch, after_lunch):
    lines = []
    lines.append(f"{date}")
    lines.append(f"{day_name}")
    lines.append("TIME,EVENT,LOCATION,POC,ATTENDEES")

    # Before lunch
    for e in before_lunch:
        lines.append(f"{e['time']},{e['event']},{e['location']},{e['poc']},{e['attendees']}")

    # Lunch
    lines.append("1100-1200,LUNCH,,,")  # lunch always inserted

    # After lunch
    for e in after_lunch:
        lines.append(f"{e['time']},{e['event']},{e['location']},{e['poc']},{e['attendees']}")

    return "\n".join(lines)


# ============================================================
#  MAIN EXECUTION
# ============================================================
def main():
    csv_file = get_latest_schedule_file()
    if not csv_file:
        print("No schedule_YYYY_MM.csv file found.")
        return

    saturday, sunday = load_events(csv_file)

    saturday = sort_events(saturday)
    sunday = sort_events(sunday)

    sat_before, sat_after = build_day(saturday)
    sun_before, sun_after = build_day(sunday)

    print("\n===== SATURDAY =====")
    print(format_day(saturday[0]["date"], "SATURDAY", sat_before, sat_after))

    print("\n===== SUNDAY =====")
    print(format_day(sunday[0]["date"], "SUNDAY", sun_before, sun_after))


if __name__ == "__main__":
    main()
