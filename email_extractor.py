import argparse, re, sys
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
def extract_emails(text, domain=None):
    found = {e.lower() for e in EMAIL.findall(text)}
    if domain: found = {e for e in found if e.endswith("@" + domain.lower())}
    return sorted(found)
def main(argv=None):
    p = argparse.ArgumentParser(description="Extract emails from a text file")
    p.add_argument("input", nargs="?"); p.add_argument("--domain")
    a = p.parse_args(argv)
    text = open(a.input, encoding="utf-8", errors="ignore").read() if a.input else sys.stdin.read()
    for e in extract_emails(text, a.domain): print(e)
    return 0
if __name__ == "__main__": raise SystemExit(main())
