import subprocess
import os
import sys

def main():
    
    if getattr(sys, 'frozen', False):
        base_dir = os.path.dirname(sys.executable)
    else:
        base_dir = os.path.dirname(os.path.abspath(__file__))

    
    rpc_exe = os.path.join(base_dir, "fl_rpc.exe")

    
    fl_exe = None
    possible_names = ["FL64.exe", "FL.exe"]

    
    for root, dirs, files in os.walk(base_dir):
        for name in possible_names:
            if name in files:
                fl_exe = os.path.join(root, name)
                break
        if fl_exe:
            break

    
    
    if not fl_exe:
        for path in [
            r"C:\Program Files\Image-Line\FL Studio 2025\FL64.exe",
            r"C:\Program Files\Image-Line\FL Studio 2024\FL64.exe",
            r"C:\Program Files\Image-Line\FL Studio 21\FL64.exe",
            r"C:\Program Files\Image-Line\FL Studio 20\FL64.exe",
            r"C:\Program Files (x86)\Image-Line\FL Studio 20\FL64.exe"
        ]:
            if os.path.exists(path):
                fl_exe = path
                break

    if not fl_exe:
        print("ERROR: FL Studio executable not found. Please ensure it is installed.")
        return

    
    
    
    rpc_process = None
    if os.path.exists(rpc_exe):
        rpc_process = subprocess.Popen([rpc_exe])

    
    fl_process = subprocess.Popen([fl_exe])
    fl_process.wait()

    
    if rpc_process:
        try:
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(rpc_process.pid)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except Exception:
            rpc_process.kill()

if __name__ == '__main__':
    main()