"""
Writes a single line of advice to a file based on environment variables.
"""

MIN_CHAR_LENGTH = 1
MAX_CHAR_LENGTH = 140
OUTPUT_ENV_VAR = 'MAKEFUN_OUTPUT_DIR'
DEFAULT_OUTPUT_DIR = '/output'
OUTPUT_FILENAME = 'entry.txt'

# one line, at most 140 code points, written to /output/entry.txt
ADVICE = "Ask for one example of a finished answer before you start. Most first-day mistakes are answers to a question nobody asked."

def write_entry():
    output_dir = os.environ.get(OUTPUT_ENV_VAR, DEFAULT_OUTPUT_DIR)
    
    if not (MIN_CHAR_LENGTH <= len(ADVICE) <= MAX_CHAR_LENGTH):
        raise ValueError(f"Advice length {len(ADVICE)} is outside {MIN_CHAR_LENGTH}..{MAX_CHAR_LENGTH}")
    
    os.makedirs(output_dir, exist_ok=True)
    file_path = os.path.join(output_dir, OUTPUT_FILENAME)
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(ADVICE)

if __name__ == "__main__":
    import os
    write_entry()
    print(f"Written {len(ADVICE)} characters.")
