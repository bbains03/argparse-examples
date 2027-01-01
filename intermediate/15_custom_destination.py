import argparse 

parser = argparse.ArgumentParser()

parser.add_argument("--file", dest="file_path", required=True)

args = parser.parse_args()

print(args.file_path)


