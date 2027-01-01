import argparse 

parser = argparse.ArgumentParser()

group = parser.add_mutually_exclusive_group(required=True)

group.add_argument("--enable", action="store_true")
group.add_argument("--disable", action="store_true")

args = parser.parse_args()

if args.enable:
    print("feature is enabled")
else: 
    print("feature is disabled")
    
