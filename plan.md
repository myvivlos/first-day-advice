# Goal
Ask for one example of a finished answer before you start. Most first-day mistakes are answers to a question nobody asked.

# Files to Touch
- main.py
- plan.md

# Files Never to Touch
- LICENSE
- README.md
- .gitignore
- .makefun/owner.json

# Ordered Steps
1. Define constants for character limits and environment variables.
2. Define the ADVICE constant.
3. Implement `write_entry()` to create the directory and write the advice to `entry.txt`.
4. Add a `__main__` guard to execute the script.
5. Run the script with `MAKEFUN_OUTPUT_DIR=out` and verify the output.

# Definition of Done
MAKEFUN_OUTPUT_DIR=out python3 main.py; the file must be one line, at most 140 characters, starting with 'Ask for one example'.

# Risks
- The output directory might not exist if not created correctly.
- The character count might exceed 140 if the advice is too long.
