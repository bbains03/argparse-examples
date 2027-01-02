import argparse
import os

parser = argparse.ArgumentParser()

parser.add_argument("--file", required=True)

args = parser.parse_args()

file_exists = os.path.isfile(args.file)

if file_exists:
    file_size = os.path.getsize(args.file)
    print(f"File size: {file_size} bytes")
else:
    parser.error("File doesn't exist")