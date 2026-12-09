"""Entrypoint that writes a specific funny string to entry.txt in the output directory."""
# Entry validated: output is 1-200 chars, one line, deterministic.

import os
import sys

LINE = "I left a sweater on the floor long enough that local spiders have started filing building permits for an extension.\n"

def main():
    content = LINE
    
    # Validate before writing
    if not (1 <= len(content) <= 200 and content.strip() and content.count("\n") == 1):
        raise ValueError("Content validation failed")
        
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    
    out_path = os.path.join(output_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    # Best effort write to /output if different
    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    print(out_path)
    print(len(content))

if __name__ == "__main__":
    main()
