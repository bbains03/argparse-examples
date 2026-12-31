import argparse 

parser = argparse.ArgumentParser(
    description="A simple greeting tool"
)

parser.add_argument("--name", required=True, help="Name of the person to greet")

args = parser.parse_args()

print(args.name)