"""List Persian wording to review in AIR JSON. Never rewrite reader text."""
import argparse
import json
import re
from pathlib import Path

DEFAULT = (
    r"آزمون|آزمود|آزمایش|تست|استقرار|دیپلوی|بیلد|انتشار|منتشر|هنگام ساخت|"
    r"آماده سازی (?:ماشین|سرور)|تدارک (?:ماشین|سرور)|شناسه همبستگی|"
    r"تراکنش|بازگردانی|مهلت زمانی|صف پیام|بارگذاری متوازن"
)


def prose(value, path="$"):
    if isinstance(value, dict):
        for key, child in value.items():
            if key not in {"code", "src", "svg"}:
                yield from prose(child, f"{path}.{key}")
    elif isinstance(value, list):
        for i, child in enumerate(value):
            yield from prose(child, f"{path}[{i}]")
    elif isinstance(value, str):
        yield path, value


def normalize(text):
    return " ".join(text.translate(str.maketrans("يك\u200c", "یک ", "ِٔ")).split())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("edition", type=Path)
    parser.add_argument("--also", action="append", default=[], help="Additional literal phrase")
    args = parser.parse_args()
    pattern = re.compile("|".join([DEFAULT] + [re.escape(normalize(s)) for s in args.also if s.strip()]))
    for path, value in prose(json.loads(args.edition.read_text(encoding="utf-8"))):
        text = normalize(value)
        for hit in pattern.finditer(text):
            print(f"{path}  {text[max(0, hit.start()-35):hit.end()+45]}")


if __name__ == "__main__":
    main()
