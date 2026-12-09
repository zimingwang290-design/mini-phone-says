"""Writes one line: the funniest thing your phone would say."""

import os

ENTRY_TEXT = "You treat my 1% battery life like an extreme sport, gasping 'stay with me' as if you didn't leave the charger three rooms away."

def main():
    # Validation
    assert isinstance(ENTRY_TEXT, str), "ENTRY_TEXT must be a string"
    assert 1 <= len(ENTRY_TEXT) <= 199, "ENTRY_TEXT must be between 1 and 199 characters"
    assert ENTRY_TEXT.strip() != "", "ENTRY_TEXT must not be blank"
    assert "\n" not in ENTRY_TEXT, "ENTRY_TEXT must be a single line"
    assert "\r" not in ENTRY_TEXT, "ENTRY_TEXT must not contain carriage returns"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    file_path = os.path.join(output_dir, "entry.txt")
    
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    
    os.chmod(file_path, 0o644)
    
    print(len(ENTRY_TEXT))

if __name__ == "__main__":
    main()
