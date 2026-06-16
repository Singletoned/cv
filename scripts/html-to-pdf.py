# /// script
# dependencies = [
#   "weasyprint",
# ]
# ///

import pathlib
import sys
from weasyprint import HTML

__here__ = pathlib.Path(__file__).parent
default_html_input_path = __here__ / ".." / "Ed_Singleton_CV.html"
default_pdf_output_path = __here__ / ".." / "Ed_Singleton_CV.pdf"


def convert_html_to_pdf(html_path, pdf_path):
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    HTML(filename=str(html_path)).write_pdf(str(pdf_path))


def main():
    html_input_path = (
        pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else default_html_input_path
    )
    pdf_output_path = (
        pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else default_pdf_output_path
    )
    convert_html_to_pdf(html_input_path, pdf_output_path)


if __name__ == "__main__":
    main()
