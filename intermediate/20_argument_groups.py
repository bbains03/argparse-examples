import argparse

parser = argparse.ArgumentParser()

server = parser.add_argument_group("Server settings")
server.add_argument("--host", default="localhost")
server.add_argument("--port", type=int, default=8000)

logging = parser.add_argument_group("Logging settings")
logging.add_argument("--debug", action="store_true")

args = parser.parse_args()

print(args.host)
print(args.port)
print(args.debug)