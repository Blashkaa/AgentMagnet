import json
import re
import sys


def _invalid(_):
    raise ValueError("Invalid JSON constant")


def compact(text):
    before = len(text.encode("utf-8"))
    if before > 65536:
        raise ValueError("Limit is 65536 UTF-8 bytes")
    json.loads(text, parse_constant=_invalid, parse_int=str, parse_float=str)
    output = re.sub(r'"(?:\\.|[^"\\])*"|\s+', lambda m: m[0] if m[0].startswith('"') else '', text)
    after = len(output.encode("utf-8"))
    return dict(output=output, before=before, after=after, saved=before-after)


def main():
    try:
        result = compact(sys.stdin.buffer.read(65537).decode("utf-8"))
        sys.stdout.buffer.write(result.pop("output").encode("utf-8") + b"\n")
        print(json.dumps(result), file=sys.stderr)
    except (ValueError, RecursionError) as exc:
        sys.exit(str(exc))
