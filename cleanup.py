import os
import sys
import signal
import subprocess
import time

def kill_processes_on_port(port=8000):
    """Kill processes using specified port"""
    try:
        if sys.platform == "win32":
            # Windows
            result = subprocess.run(
                f'netstat -ano | findstr :{port}',
                shell=True,
                capture_output=True,
                text=True
            )
            
            for line in result.stdout.strip().split('\n'):
                if 'LISTENING' in line:
                    parts = line.strip().split()
                    pid = parts[-1]
                    
                    try:
                        os.kill(int(pid), signal.SIGTERM)
                        print(f"Killed process {pid} on port {port}")
                        time.sleep(0.5)
                    except:
                        try:
                            subprocess.run(f'taskkill /F /PID {pid}', shell=True)
                        except:
                            pass
        
        else:
            # Linux/Mac
            result = subprocess.run(
                f'lsof -ti:{port}',
                shell=True,
                capture_output=True,
                text=True
            )
            
            pids = result.stdout.strip().split()
            for pid in pids:
                try:
                    os.kill(int(pid), signal.SIGTERM)
                    print(f"Killed process {pid} on port {port}")
                except:
                    pass
    
    except Exception as e:
        print(f"Error killing processes: {e}")

def kill_python_processes():
    """Kill all Python processes from this app"""
    current_pid = os.getpid()
    
    try:
        # Kill Pygame processes
        if sys.platform == "win32":
            subprocess.run('taskkill /F /IM python.exe 2>nul', shell=True)
            subprocess.run('taskkill /F /IM pythonw.exe 2>nul', shell=True)
        else:
            # Linux/Mac - kill by name pattern
            subprocess.run("pkill -f 'python.*main.py'", shell=True)
            subprocess.run("pkill -f 'python.*server.py'", shell=True)
    
    except Exception as e:
        print(f"Error killing Python processes: {e}")

def main():
    print("=" * 50)
    print("Cleaning up Python Launcher processes...")
    print("=" * 50)
    
    # Kill processes on port 8000
    kill_processes_on_port(8000)
    
    # Kill Python processes
    kill_python_processes()
    
    # Check if port is free
    time.sleep(1)
    
    try:
        import socket
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        result = sock.connect_ex(('127.0.0.1', 8000))
        sock.close()
        
        if result == 0:
            print("\n[WARNING]  Warning: Port 8000 is still in use!")
            print("Try running as Administrator or restart your computer.")
        else:
            print("\n[SUCCESS] Port 8000 is now free!")
    
    except:
        pass
    
    print("\nCleanup completed. Press Enter to exit...")
    input()

if __name__ == "__main__":
    main()