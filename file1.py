import subprocess
import sys

print("File 1 is running...")

# Starts file2.py using the exact same Python interpreter and waits for it to finish
subprocess.run([sys.executable, "file2.py"])

print("File 2 has finished! Back to File 1.")
