from simple_watcher import process_all
import subprocess


# Step A → B
process_all(
    input_folder="data/B1",
    output_folder="data/C1",
    model="llama3.1:8b",
    prompt="answer with excactly 3 words, each separated by one space. pick 3 words that are connected to this word: ",
    move_original_to="data/D1",
)

# Trigger next step (non-blocking)
subprocess.Popen(["python", "A2P_A2ST.py"])