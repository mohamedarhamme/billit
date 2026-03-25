import subprocess
import time
import os

def main():
    # 1. Start the Django server completely invisibly
    server = subprocess.Popen(
        ["python", "manage.py", "runserver", "0.0.0.0:8000"], 
        creationflags=subprocess.CREATE_NO_WINDOW
    )
    
    # Give the server 1.5 seconds to start up
    time.sleep(1.5)
    
    # 2. Open Microsoft Edge in an isolated "App" mode (no tabs, looks like a real desktop app)
    # Using an isolated profile forces Windows to WAIT until you close this specific window
    profile_dir = os.path.join(os.environ["TEMP"], "BillIt_App_Profile")
    
    edge_cmd = f'start /WAIT msedge.exe --app="http://127.0.0.1:8000" --user-data-dir="{profile_dir}"'
    os.system(edge_cmd)
    
    # 3. As soon as you click the 'X' to close the App Window, this line runs and kills the server!
    server.kill()

if __name__ == "__main__":
    main()
