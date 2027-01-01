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

## Intermediate Examples (11–20)

| # | Example | Purpose |
|---|---|---|
| 11 | Fixed arguments | Accept an exact number of values |
| 12 | Append arguments | Collect repeated arguments into a list |
| 13 | Verbosity | Count repeated flags |
| 14 | Mutually exclusive | Prevent conflicting arguments |
| 15 | Custom destination | Customize parsed attribute names |
| 16 | Float arguments | Accept decimal numbers and perform calculations |
| 17 | Port validation | Implement custom input validation |
| 18 | Optional positional | Accept optional positional arguments |
| 19 | Subcommands | Support multiple program operations |
| 20 | Argument groups | Organize arguments into categories |

## Intermediate Takeaways

- Defining arguments and parsing arguments are separate operations.
- The Namespace object stores parsed argument values.
- dest determines the attribute name used to access an argument.
- Subcommands allow a CLI to perform different operations.
- Argument groups improve help documentation.
- Mutually exclusive groups prevent conflicting inputs.
- parser.error() reports invalid input and terminates execution.

## Key Takeaways

- argparse connects command-line inputs to Python program logic.
- ArgumentParser() creates a parser object.
- add_argument() defines accepted inputs.
- parse_args() returns a Namespace object containing parsed values.
- Argument definitions determine the attributes available on args.
- argparse supports automatic type conversion and input validation.
- Command-line arguments allow programs to receive different inputs without modifying source code.
