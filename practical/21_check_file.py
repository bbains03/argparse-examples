import argparse
import os

parser = argparse.ArgumentParser()

parser.add_argument("--file", required=True)

args = parser.parse_args()

if os.path.isfile(args.file):
    print("File exists")
else:
    print("File doesn't exist")