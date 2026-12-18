import json
settings = "./settings.jsonc"


def toggle(setting):
    with open(settings,"r") as f:
        file = json.loads(f.read())

    file[setting] =  str(not file[setting]).lower()
    
    with open(settings,"w") as f:
         json.dump(file, f, indent=4)   


toggle("icons")
