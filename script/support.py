import json
import os
import sys

settings = os.path.expanduser("~/Projects/snack_bar/objects/settings.jsonc")
if os.path.exists(settings) and len(sys.argv) > 1:
    with open(settings, "r") as f:
        data = json.load(f)
       
    if len(sys.argv) == 2:
        key = sys.argv[1]
        data[key] = not data[key]
    if len(sys.argv) == 3:
        key, value = sys.argv[1], sys.argv[2]
        data[key][value] = not data[key][value]

    with open(settings, "w") as f:
        json.dump(data, f, indent=4)



