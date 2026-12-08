# /// script
# dependencies = [
#   "jinja2",
#   "pyyaml",
#   "pypugjs",
# ]
# ///

import pathlib
import sys

import jinja2
import yaml

__here__ = pathlib.Path(__file__).parent
template_dir = __here__ / ".." / "templates"
default_cv_data_path = __here__ / ".." / "cv.yml"
default_cv_output_path = __here__ / ".." / "Ed_Singleton_CV.html"

jinja_env = jinja2.Environment(
    loader=jinja2.FileSystemLoader([template_dir]),
    extensions=["pypugjs.ext.jinja.PyPugJSExtension"],
)


def format_date(date_or_string):
    if isinstance(date_or_string, str):
        return date_or_string
    else:
        return date_or_string.strftime("%b %Y")


def render(data):
    template = jinja_env.get_template("template.pug")
    content = template.render(format_date=format_date, **data)
    return content


def get_data(filepath):
    with filepath.open() as f:
        data = yaml.safe_load(f)
    return data


def write_content(output_file, content):
    output_file.parent.mkdir(parents=True, exist_ok=True)
    with output_file.open("w") as f:
        f.write(content)


def main():
    cv_data_path = (
        pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else default_cv_data_path
    )
    cv_output_path = (
        pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else default_cv_output_path
    )
    data = get_data(cv_data_path)
    content = render(data)
    write_content(cv_output_path, content)


if __name__ == "__main__":
    main()
