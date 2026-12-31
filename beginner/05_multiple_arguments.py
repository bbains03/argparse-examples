import argparse 

parser = argparse.ArgumentParser()

parser.add_argument("--name", required=True)
parser.add_argument("--age", type=int, required=True)

args = parser.parse_args()

print(f"My name is {args.name}")
print(f"I am {args.age} years old")

