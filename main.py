"""The 3AM Commit Message — make.fun entry. Writes one funny line into /output/entry.txt (OUTPUT_DIR env override for local runs). Stdlib only, deterministic, no network, no randomness, no clock."""
import os
LINE = ("fix: said sorry to the code and it started working, do not question this")
OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
def main() -> None:
    assert 1 <= len(LINE) <= 139, "entry must be 1-139 characters"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert LINE.strip() == LINE and LINE.strip(), "entry must not be blank"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == LINE, "entry.txt does not match the line"
    print(LINE)
if __name__ == "__main__":
    main()
