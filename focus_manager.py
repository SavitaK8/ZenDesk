import psutil
import time
import threading

class FocusManager:
    def __init__(self):
        self.is_focused = False
        self.blocked_apps = ["discord", "steam", "spotify", "epicgames", "telegram"]
        self.focus_thread = None
        self.start_time = None
        self.logs = []

    def add_app_to_block(self, app_name):
        app_name = app_name.lower().strip()
        if app_name and app_name not in self.blocked_apps:
            self.blocked_apps.append(app_name)

    def remove_app_to_block(self, app_name):
        app_name = app_name.lower().strip()
        if app_name in self.blocked_apps:
            self.blocked_apps.remove(app_name)

    def start_focus_session(self):
        if not self.is_focused:
            self.is_focused = True
            self.start_time = time.time()
            self.logs = []
            self.focus_thread = threading.Thread(target=self._monitor_processes)
            self.focus_thread.daemon = True
            self.focus_thread.start()
            return True
        return False

    def stop_focus_session(self):
        self.is_focused = False
        if self.start_time:
            duration = int((time.time() - self.start_time) / 60)
            self.logs.append(f"Focus session ended. Duration: {duration} minutes.")
        return True

    def _monitor_processes(self):
        """Continuously monitors processes and terminates blocked ones."""
        while self.is_focused:
            for proc in psutil.process_iter(['name']):
                try:
                    name = proc.info['name'].lower()
                    # Check if any blocked keyword is in the process name
                    # e.g., 'discord.exe' matches 'discord'
                    for blocked in self.blocked_apps:
                        if blocked in name:
                            proc.terminate()
                            self.logs.append(f"Auto-closed distracting app: {name}")
                except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                    pass
            time.sleep(3) # Check every 3 seconds
            
    def get_logs(self):
        return self.logs
