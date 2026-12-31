import argparse

parser = argparse.ArgumentParser()

parser.add_argument("--age", type=int, required=True)

args = parser.parse_args()

next_age = args.age + 1

print(f"Next year you will be {next_age} years old")
