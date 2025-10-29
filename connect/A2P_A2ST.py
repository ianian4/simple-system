from simple_watcher import process_all
import subprocess


# Step A → B
process_all(
    input_folder="data/A2P",
    output_folder="data/A2ST",
    model="llama3.1:8b",
    prompt="answer only with one letter: Y or N. is this text personal data about ian? Y for yes and N for no: ",
    next_y=["python", "B_C.py"],   # only runs if AI says "Y"
    next_n=["python", "A1_B1.py"]  # only runs if AI says "N"
)

# Trigger next step (non-blocking)
subprocess.Popen(["python", "A2P_A2ST.py"])