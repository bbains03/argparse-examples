import argparse
import os

parser = argparse.ArgumentParser()

parser.add_argument("--directory", default=".")

args = parser.parse_args()

direct = os.listdir(args.directory)

for directory in direct:
    print(directory)
