import argparse

parser = argparse.ArgumentParser()

subparsers = parser.add_subparsers(dest="command", required=True)

subparsers.add_parser("start")
subparsers.add_parser("stop")

args = parser.parse_args()

if args.command == "start":
    print("Application Started")
else:
    print("Application Stopped")

