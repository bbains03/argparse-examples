import argparse 

parser = argparse.ArgumentParser()

parser.add_argument("--name", required=True, help="Enter your name")

args = parser.parse_args()

def greet(name):
    return f"Hello, {name}!"

result = greet(args.name)

print(result)

