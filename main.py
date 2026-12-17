import os

TEXT = (
    "The job was idempotent: I ruined the monthly report once, "
    "then every minute faithfully re-ruined it 1,439 more times."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
