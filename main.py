import os

ENTRY = (
    "One star: at 6:30 it screams like I owe it money, "
    "and snooze just offers a nine-minute payment plan."
)


def write_entry(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        try:
            write_entry(os.path.join(output_dir, "entry.txt"))
            return
        except OSError:
            pass
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    write_entry(os.path.join(repo_dir, "output", "entry.txt"))


if __name__ == "__main__":
    main()
