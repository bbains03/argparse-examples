import argparse

parser = argparse.ArgumentParser()

parser.add_argument("--host", default="localhost")
parser.add_argument("--port", type=int, default=8000)
parser.add_argument("--debug", action="store_true")

args = parser.parse_args()

config = vars(args)

print(config)

