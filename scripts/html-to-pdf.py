# /// script
# dependencies = [
#   "weasyprint",
# ]
# ///

import pathlib
from weasyprint import HTML

__here__ = pathlib.Path(__file__).parent
html_input_path = __here__ / ".." / "cv.html"
pdf_output_path = __here__ / ".." / "cv.pdf"


def convert_html_to_pdf(html_path, pdf_path):
    HTML(filename=str(html_path)).write_pdf(str(pdf_path))


def main():
    convert_html_to_pdf(html_input_path, pdf_output_path)


if __name__ == "__main__":
    main()
