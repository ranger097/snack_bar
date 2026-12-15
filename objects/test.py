import json
settings = "./settings.jsonc"

with open(settings,"r") as f:
    file = json.loads(f.read())

file["icons"] = "false"

with open(settings,"w") as f:
     json.dump(file, f, indent=4)   
