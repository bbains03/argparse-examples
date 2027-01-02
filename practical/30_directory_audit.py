import argparse
import os

parser = argparse.ArgumentParser()

parser.add_argument("--directory", default=".")
parser.add_argument("--extension", default=".py")

args = parser.parse_args()

count = 0
total_size = 0

for root, directories, files in os.walk(args.directory):
    for filename in files:
        if filename.endswith(args.extension):
            count += 1
            file_path = os.path.join(root, filename)
            file_size = os.path.getsize(file_path)
            total_size += file_size

print(f"Matching files: {count}")
print(f"Total size: {total_size} bytes")
