import argparse 

parser = argparse.ArgumentParser()

parser.add_argument("--a", type=float, required=True)
parser.add_argument("--b", type=float, required=True)
parser.add_argument("--operation", choices=["add", "subtract", "multiply", "divide"], required=True)

args = parser.parse_args()

if args.operation == "add":
    result = args.a + args.b 

elif args.operation == "subtract":
    result = args.a - args.b

elif args.operation == "multiply":
    result = args.a * args.b

elif args.operation == "divide":
    if args.b == 0:
        parser.error("Cannot divide by zero")

    result = args.a / args.b

print(result)