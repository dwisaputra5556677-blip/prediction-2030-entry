import os

ENTRY = "By 2030, the office robot barista knows everyone's order, but meetings still start with 'Can you hear me now?'"

def validate(text):
    assert 1 <= len(text) <= 160, "entry must be 1..160 characters"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert "http" not in text.lower(), "entry must not contain links"

def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
