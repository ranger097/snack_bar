import json

settings = "../objects/settings.jsonc"


def toggle(setting,sub_setting=None):
    with open(settings,"r") as f:
        file = json.loads(f.read())

    if sub_setting == None:
        file[setting] = not file[setting]
    else:
        file[setting][sub_setting] = not file[setting][sub_setting]

    with open(settings,"w") as f:
         json.dump(file, f, indent=4)   

def set(new, setting, sub_setting=None):
    with open(settings,"r") as f:
        file = json.loads(f.read())

    if sub_setting == None:
        file[setting] = new
    else:
        file[setting][sub_setting] = new

    with open(settings,"w") as f:
         json.dump(file, f, indent=4) 
