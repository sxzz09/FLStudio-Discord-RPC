import time
import psutil
import pygetwindow as gw
from pypresence import Presence


CLIENT_ID = '1535479548458827776'
LARGE_IMAGE = 'fl_studio_logo'

RPC = Presence(CLIENT_ID)

def is_fl_studio_running():
    
    for proc in psutil.process_iter(['name']):
        try:
            if proc.info['name'] in ['FL64.exe', 'FL.exe']:
                return True
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass
    return False

def get_project_name():
    
    windows = gw.getWindowsWithTitle('FL Studio')
    for win in windows:
        title = win.title
        
        
        if 'Visual Studio Code' in title or 'Explorador' in title:
            continue

        
        if ' - FL Studio' in title:
            
            project = title.split(' - FL Studio')[0].strip()
            return project if project else "Proyecto sin título"
            
    return "untitled project"

def main():
    connected = False
    start_time = None

    print("Starting")

    while True:
        fl_running = is_fl_studio_running()

        if fl_running:
            if not connected:
                try:
                    RPC.connect()
                    connected = True
                    start_time = int(time.time())
                    print("Discord RPC Online")
                except Exception as e:
                    print(f"Waiting for Discord ({e})")
                    time.sleep(5)
                    continue

            project_name = get_project_name()

            
            RPC.update(
                details=f"Working on {project_name}",
                state="Making music",
                large_image=LARGE_IMAGE,
                large_text="FL Studio",
                start=start_time
            )
        else:
            if connected:
                RPC.clear()
                RPC.close()
                connected = False
                start_time = None
                print("FL Studio has been closed. Discord RPC disconnected.")

        time.sleep(15)  

if __name__ == '__main__':
    main()