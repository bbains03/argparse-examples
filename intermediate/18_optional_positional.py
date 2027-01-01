import argparse 

parser = argparse.ArgumentParser()

parser.add_argument("name", nargs="?", default="Guest")

args = parser.parse_args()

print(args.name)
