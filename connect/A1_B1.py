from simple_watcher import process_all
import subprocess
import re
import os

def split_into_word_files(text, fname):
    """
    Split the text into words and return a placeholder string
    (since process_all expects a text output).
    But the real work — writing each word file — happens here.
    """
    # make sure output folder exists
    base_output_folder = "data/B1"
    os.makedirs(base_output_folder, exist_ok=True)

    # extract base filename (without extension)
    base_name = os.path.splitext(fname)[0]

    # split words (simple regex: words only, ignoring punctuation)
    words = re.findall(r"\b\w+\b", text)

    # write each word to its own file
    for w in words:
        out_path = os.path.join(base_output_folder, f"{base_name}_{w}.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(w)

    print(f"[SplitWords] Created {len(words)} files from {fname}")

    # optional: return something to save in the “main” output folder
    return f"Split {len(words)} words from {fname}"

# Run it using process_all — no Ollama, just Python
process_all(
    input_folder="data/A1",
    output_folder="data/B1",
    model=None,
    prompt=None,
    func=split_into_word_files,   # uses our Python function
    move_original_to="data/A2"
)

subprocess.Popen(["python", "B1_C1.py"])