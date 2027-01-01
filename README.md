# argparse-examples

30 practical examples demonstrating command-line argument parsing in Python.

## Module Used

| Module | Purpose |
|---|---|
| argparse | Receives, parses and validates command-line arguments. |

Part of Python's standard library. No external installation required.

## Beginner Examples (01–10)

| # | Example | Purpose |
|---|---|---|
| 01 | Basic parser | Receive named terminal arguments |
| 02 | Positional arguments | Receive arguments based on position |
| 03 | Default values | Provide fallback values |
| 04 | Integer arguments | Convert and validate input types |
| 05 | Multiple arguments | Accept multiple named inputs |
| 06 | Boolean flags | Enable or disable functionality |
| 07 | Argument choices | Restrict accepted values |
| 08 | Short arguments | Support short and long argument names |
| 09 | Multiple values | Receive multiple values as a list |
| 10 | Help messages | Generate command-line documentation |

## Key Takeaways

- argparse connects command-line inputs to Python program logic.
- ArgumentParser() creates a parser object.
- add_argument() defines accepted inputs.
- parse_args() returns a Namespace object containing parsed values.
- Argument definitions determine the attributes available on args.
- argparse supports automatic type conversion and input validation.
- Command-line arguments allow programs to receive different inputs without modifying source code.
