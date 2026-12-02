"""Main entry point for the configuration converter."""
import sys
import json
from src.config_parser import parse_config

EXPECTED_ARGS = 3
SUCCESS_CODE = 0
ERROR_CODE = 1

def main():
    """Execute main CLI application logic."""
    if len(sys.argv) != EXPECTED_ARGS:
        print("Usage: python -m src.main <input> <output>")
        sys.exit(ERROR_CODE)

    input_path = sys.argv[1]
    output_path = sys.argv[2]

    try:
        with open(input_path, 'r', encoding='utf-8') as f_in:
            text = f_in.read()

        result = parse_config(text)

        with open(output_path, 'w', encoding='utf-8') as f_out:
            json.dump(result, f_out, indent=4, ensure_ascii=False)

        print("Success: Configuration converted.")
        sys.exit(SUCCESS_CODE)
    except Exception as error:
        print("Error during processing: " + str(error))
        sys.exit(ERROR_CODE)

if __name__ == '__main__':
    main()
