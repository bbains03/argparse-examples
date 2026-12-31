import argparse 

parser = argparse.ArgumentParser()

parser.add_argument(
    "--env",
    choices=["development", "testing", "production"],
    default="development"
)

args = parser.parse_args()

print(args.env)
