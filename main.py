import os

ENTRY = "I asked AI to write a one-liner about deadlines—it replied tomorrow."
LIMIT = 280


def run():
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry is empty")
    if len(line) > LIMIT:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(line), LIMIT)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    run()
