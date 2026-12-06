import subprocess
import sys

# --- Put all of File 1's code here ---
print("File 1 is doing its job...")
x = 10 + 20
print(f"File 1 finished its calculation: {x}")

# --- Very last line of File 1: Launch File 2 ---
subprocess.run([sys.executable, "file2.py"], check=True)

