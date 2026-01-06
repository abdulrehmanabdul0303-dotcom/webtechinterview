import subprocess
import os

print("Running tests...")
with open('test_output.txt', 'w') as f:
    try:
        subprocess.run(['venv\\Scripts\\python', 'manage.py', 'test'], stdout=f, stderr=f, text=True)
        print("Tests finished.")
    except Exception as e:
        f.write(f"\nExecution failed: {e}")
        print(f"Execution failed: {e}")
