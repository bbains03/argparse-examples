import argparse
from datetime import date

today = date.today()

parser = argparse.ArgumentParser()

parser.add_argument("--deadline", required=True)

args = parser.parse_args()

iso_date = date.fromisoformat(args.deadline)

remaining_days = iso_date - today

print(f" Days:remaining {remaining_days.days}")

