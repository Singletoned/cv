"""List terms from a job advert that a built CV does not contain.

Reads the text an applicant tracking system would see (pdftotext of each built
PDF) and reports advert terms missing from it, most frequent first. Terms are:
entries in scripts/ats_terms.txt found in the advert, acronyms, capitalised
names and phrases, and tech-style tokens (Node.js, CI/CD, C#). It is a prompt
for judgement, not a score: some missing terms will be irrelevant.
"""

import collections
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST_DIR = ROOT / "dist"
TERMS_PATH = pathlib.Path(__file__).resolve().parent / "ats_terms.txt"
PDF_NAME = "Ed_Singleton_CV.pdf"
MIN_TERM_LENGTH = 2
CAPITALISED_PHRASE = re.compile(r"\b[A-Z][A-Za-z0-9+#.]*(?:[ -][A-Z][A-Za-z0-9+#.]*)*\b")
TECH_TOKEN = re.compile(r"\b[A-Za-z][A-Za-z0-9]*(?:[./+#][A-Za-z0-9+#]*)+")
COMMON_WORDS = set("""
a about above across after all also an and any are as at be been being both but by can
could day days do does each etc experience for from good great has have help how i if in
into is it its join just key looking make may more most must new no not of on one or our
out over own part per plus role roles should so some such team than that the their them
then there these they this those through to up us use using we well what when where which
while who will with within work working would you your years year ideally including
strong excellent proven ability able skills skilled knowledge understanding desirable familiarity familiar
essential required requirements responsibilities about benefits salary location remote
hybrid contract permanent day-rate rate inside outside ir35 uk london please apply
monday tuesday wednesday thursday friday january february march april may june july
august september october november december
""".split())


def load_vocabulary():
    lines = TERMS_PATH.read_text().splitlines()
    return [line.strip() for line in lines if line.strip() and not line.startswith("#")]


def normalise(text):
    return re.sub(r"\s+", " ", text).lower()


def contains(haystack, term):
    pattern = r"(?<![a-z0-9])" + re.escape(term.lower()) + r"(?![a-z0-9])"
    return re.search(pattern, haystack) is not None


def candidate_terms(advert, vocabulary):
    counts = collections.Counter()
    flat = normalise(advert)
    for term in vocabulary:
        hits = len(re.findall(r"(?<![a-z0-9])" + re.escape(term.lower()) + r"(?![a-z0-9])", flat))
        if hits:
            counts[term] += hits
    for sentence in re.split(r"[.!?\n•\-*:;]\s", advert):
        for match in CAPITALISED_PHRASE.finditer(sentence):
            term = match.group().strip(" .-")
            words = term.lower().split()
            while words and words[0] in COMMON_WORDS:
                words.pop(0)
            if not words or all(w in COMMON_WORDS for w in words):
                continue
            term = " ".join(term.split()[-len(words):])
            if len(term) >= MIN_TERM_LENGTH:
                counts[term] += 1
        for match in TECH_TOKEN.finditer(sentence):
            counts[match.group().rstrip(".")] += 1
    merged = collections.Counter()
    canonical = {}
    for term, n in counts.items():
        key = term.lower()
        canonical.setdefault(key, term)
        merged[canonical[key]] += n
    return merged


def pdf_text(pdf_path):
    result = subprocess.run(
        ["pdftotext", str(pdf_path), "-"], check=True, capture_output=True, text=True
    )
    return normalise(result.stdout)


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: ats_check.py <job-advert.txt>")
    advert_path = pathlib.Path(sys.argv[1])
    if not advert_path.is_file():
        sys.exit(f"job advert not found: {advert_path} (it must be inside the repository)")
    pdfs = sorted(DIST_DIR.glob(f"*/{PDF_NAME}"))
    if not pdfs:
        sys.exit("no built CVs in dist/; run `make build` first")
    terms = candidate_terms(advert_path.read_text(), load_vocabulary())
    for pdf in pdfs:
        cv = pdf_text(pdf)
        missing = [(t, n) for t, n in terms.most_common() if not contains(cv, t)]
        print(f"\n== {pdf.parent.name}: {len(missing)} of {len(terms)} advert terms missing")
        for term, n in missing:
            print(f"  {n:3d}  {term}")


if __name__ == "__main__":
    main()
