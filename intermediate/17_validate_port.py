import argparse 

parser = argparse.ArgumentParser()

parser.add_argument("--port", type=int, default=8000)

args = parser.parse_args()

if args.port < 1 or args.port > 65535:
    parser.error("Port must be between 1 and 65535")
else: 
    print(args.port)

