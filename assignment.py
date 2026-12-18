import json
from math import ceil


def parse_line(line):
    parts = line.replace("\n", "").split(",")
    if len(parts) != 2:
        raise ValueError("expected 2 values")
    dish = parts[0].strip().lower()
    portions_text = parts[1].strip()
    if not portions_text.isdigit():
        raise ValueError("portions must be a whole number")
    portions = int(portions_text)
    if portions < 1 or portions > 150:
        raise ValueError("portions must be from 1 to 150")
    row_entry = (dish, portions)
    return row_entry


def trolleys_needed(portions):
    return ceil(portions / 20)


def load_totals(filename):
    try:
        with open(filename) as file:
            totals_map = json.load(file)
    except FileNotFoundError:
        return {}
    return totals_map


assert parse_line("plov,80\n") == ("plov", 80)
assert parse_line(" Salad , 30 ") == ("salad", 30)
assert trolleys_needed(45) == 3
assert trolleys_needed(40) == 2
assert trolleys_needed(1) == 1
assert load_totals("no_such_file.json") == {}

totals = load_totals("totals.json")
lines = []
found = True
try:
    with open("today.csv") as file:
        file.readline()
        for line in file:
            lines.append(line)
except FileNotFoundError:
    print("File today.csv not found")
    found = False

if found:
    accepted = 0
    rejected = 0
    today_portions = 0
    errors = []
    line_number = 1
    for line in lines:
        line_number += 1
        if line.strip() == "":
            continue
        try:
            dish, portions = parse_line(line)
        except ValueError as error:
            rejected += 1
            errors.append(f"line {line_number}: {error}")
        else:
            totals[dish] = totals.get(dish, 0) + portions
            today_portions += portions
            accepted += 1

    with open("errors.txt", "w") as file:
        for message in errors:
            file.write(message + "\n")

    with open("totals.json", "w") as file:
        json.dump(totals, file, indent=2)

    with open("history.txt", "a") as file:
        file.write(f"{accepted} accepted, {rejected} rejected, {today_portions} portions\n")

    print(f"Accepted orders: {accepted}")
    print(f"Rejected orders: {rejected}")
    print(f"Portions today: {today_portions}")
    print(f"Trolleys needed: {trolleys_needed(today_portions)}")
    if not totals:
        print("Totals: none")
    else:
        print("Totals:")
        top_dish = None
        top_portions = 0
        for dish, portions in totals.items():
            print(f"  {dish}: {portions}")
            if top_dish is None or portions > top_portions:
                top_dish = dish
                top_portions = portions
        print(f"Top dish: {top_dish} ({top_portions} portions)")