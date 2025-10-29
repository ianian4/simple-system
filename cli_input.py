import os
import time
import subprocess

def main():
    os.makedirs("data/A", exist_ok=True)

    while True:
        try:
            text = input("Enter text (or just press Enter to quit): ").strip()
            if not text:
                break

            # create a unique filename
            fname = f"{int(time.time())}.txt"
            fpath = os.path.join("data/A", fname)

            with open(fpath, "w", encoding="utf-8") as f:
                f.write(text)

            print(f"[CLI] Saved input → {fpath}")

            # run A_B.py immediately
            subprocess.run(["python", "A_B.py"])

        except KeyboardInterrupt:
            print("\n[CLI] Exiting.")
            break

if __name__ == "__main__":
    main()
