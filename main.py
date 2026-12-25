ENTRY = "Goodbye. At one percent I bequeath my 47 tabs, 200 screenshots of nothing, and unsent drafts to 'Hi'. Flashlight carried too much. Charger never loved me…"

if len(ENTRY) > 158:
    raise SystemExit("entry exceeds 158-character limit")

import os


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
