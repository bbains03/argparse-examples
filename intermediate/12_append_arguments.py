import argparse 

parser = argparse.ArgumentParser()

parser.add_argument("--tag", action="append")

args = parser.parse_args()

print(args.tag)
