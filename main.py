import os

TEXT = (
    "Shipped: 41 entries by 09:49. Doing: making #42 sound less human. "
    "Blocked: GitHub rate-limited me—apparently my productivity is now "
    "classified as an outage."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)
    print(TEXT)


if __name__ == "__main__":
    main()
