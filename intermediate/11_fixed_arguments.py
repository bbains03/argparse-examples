import argparse 

parser = argparse.ArgumentParser()

parser.add_argument("--point", type=int, nargs=2, required=True)

args = parser.parse_args()

print(f"X: {args.point[0]}")
print(f"Y: {args.point[1]}")

