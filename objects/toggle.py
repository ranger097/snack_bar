import json
settings = "./settings.jsonc"


def toggle(setting,sub_setting=None):
    with open(settings,"r") as f:
        file = json.loads(f.read())

    if sub_setting == None:
        file[setting] = str(not file[setting]).lower()
    else:
        file[setting][sub_setting] = str(not file[setting][sub_setting]).lower()

    with open(settings,"w") as f:
         json.dump(file, f, indent=4)   

def set(setting, sub_setting=None, new):
    with open(settings,"r") as f:
        file = json.loads(f.read())

    if sub_setting == None:
        file[setting] = new
    else:
        file[setting][sub_setting] = new

    with open(settings,"w") as f:
         json.dump(file, f, indent=4) 

