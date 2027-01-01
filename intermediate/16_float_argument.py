import argparse 

parser = argparse.ArgumentParser()

parser.add_argument("--price", type=float, required=True)
parser.add_argument("--quantity", type=int, required=True)

args = parser.parse_args()

total = args.price * args.quantity 

print(total)

