import argparse 
import os 

parser = argparse.ArgumentParser()

parser.add_argument(
    "--env",
    default=os.getenv("APP_ENV", "development")
)

args = parser.parse_args()

print(args.env)