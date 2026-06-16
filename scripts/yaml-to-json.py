# /// script
# dependencies = [
#   "pyyaml",
# ]
# ///

import json
import pathlib
import sys
from datetime import date

import yaml


def encode_json_value(value):
    if isinstance(value, date):
        return value.isoformat()

    raise TypeError(
        f"Object of type {value.__class__.__name__} is not JSON serializable"
    )


DEFAULT_INPUT_PATH = pathlib.Path("cv.yml")
DEFAULT_OUTPUT_PATH = pathlib.Path("Ed_Singleton_CV.json")


def yaml_to_json(filepath, json_output_path):
    with filepath.open() as f:
        data = yaml.safe_load(f)

    json_output_path.parent.mkdir(parents=True, exist_ok=True)
    with json_output_path.open("w") as f:
        json.dump(data, f, indent=2, default=encode_json_value)
        f.write("\n")


if __name__ == "__main__":
    filepath = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_INPUT_PATH
    output_path = (
        pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else DEFAULT_OUTPUT_PATH
    )
    yaml_to_json(filepath, output_path)
