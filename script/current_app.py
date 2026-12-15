import subprocess
import os
import shlex
import json
import time
icons = False

hyprctl_clients_cmd = "hyprctl -j clients"
active_windows = subprocess.run(shlex.split(hyprctl_clients_cmd),
                                    capture_output=True,
                                    text=True).stdout
hyprland_windows = json.loads(active_windows)
hypr_json = json.dumps(hyprland_windows, indent=2)
hypr_class = [{"class" : line.get("class")}for line in hyprland_windows]
hypr_class = [line["class"] for line in hypr_class]
favorites = ["discord", "google", "kitty", "dolphin"]

output = ""
for app in favorites:
    for line in hypr_class:
        if app in line:
            if app == "kitty" and icons == True:
                output += "󰄛 "
            else:    
                output += app + " "    

print(output, flush=True)
    
