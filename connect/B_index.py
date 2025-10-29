# B_Index.py
import os
from simple_watcher import process_all

def build_index_func(content, fname):
    """
    Takes the content of a context file (25 words separated by spaces)
    and returns a string to be merged into a global index later.
    """
    entries = []
    # Each word is a "tag" with implicit strength (1)
    # or you can modify parsing if you later include (x) values
    for tag in content.split():
        entries.append(f"{tag.strip()}({fname})")
    return "\n".join(entries)


def build_index(input_folder="data/B", output_file="data/index.txt"):
    """
    Reads all context files (25 words each) and builds a tag index.
    """
    index = {}

    for fname in os.listdir(input_folder):
        fpath = os.path.join(input_folder, fname)
        if not os.path.isfile(fpath):
            continue

        with open(fpath, "r", encoding="utf-8") as f:
            content = f.read().strip()

        # each word is a tag
        for tag in content.split():
            if not tag:
                continue
            entry = f"{fname}(1)"  # default strength = 1
            if tag not in index:
                index[tag] = [entry]
            elif entry not in index[tag]:
                index[tag].append(entry)

    # Write index to file
    with open(output_file, "w", encoding="utf-8") as out:
        for tag, entries in sorted(index.items()):
            out.write(f"{tag}: {', '.join(entries)}\n")

    print(f"[Index] Saved → {output_file}")


if __name__ == "__main__":
    build_index()
