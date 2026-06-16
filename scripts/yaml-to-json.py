# /// script
# dependencies = [
#   "pyyaml",
# ]
# ///

import json
import pathlib
from datetime import date

import yaml


def encode_json_value(value):
    if isinstance(value, date):
        return value.isoformat()

    raise TypeError(
        f"Object of type {value.__class__.__name__} is not JSON serializable"
    )


def yaml_to_json(filepath):
    with filepath.open() as f:
        data = yaml.safe_load(f)

    json_output_path = filepath.with_suffix(".json")
    with json_output_path.open("w") as f:
        json.dump(data, f, indent=2, default=encode_json_value)
        f.write("\n")


if __name__ == "__main__":
    filepath = pathlib.Path("cv.yml")
    yaml_to_json(filepath)
