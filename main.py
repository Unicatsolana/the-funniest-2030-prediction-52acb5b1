import os

ENTRY = "By 2030, our family group chat will have 14 relatives, 9 assistants, and Grandma, who still replies to each of us by name."

def validate_line(line):
    # Kit gate: /output/entry.txt is UTF-8, 1-160 characters, one line.
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip() or not line.strip():
        raise ValueError("entry must not be blank or padded")
    line.encode("utf-8")
    return line

def main():
    validate_line(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(path)
    print(ENTRY)
    print(len(ENTRY))

if __name__ == "__main__":
    main()
