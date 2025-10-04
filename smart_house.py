def device_new(*args, **kwargs):
    # Extract name if provided
    name = kwargs.pop("name", args[0] if args else "unnamed")
    return {
        "name": name,
        "_class": Device,
    }

def make(cls, *args, **kwargs):
    return cls["_new"](*args, **kwargs) | {"_class": cls}

def call(obj,  method_name, *args):
    method = find(obj["_class"], method_name)
    return method(obj, *args)

def find(cls, method_name):
    if cls is None:
        return NotImplemented
    if method_name in cls:
        return cls[method_name]
    return find(cls["_parent"], method_name)

Device = {
    "name": "name",
    "location": "location",
    "base_power": 0.0,
    "status": "on",
}


def toggle_status(device):
    if device["status"] == "on":
        device["status"] = "off"
    device["status"] = "on"

Connectable = {
    "connected":False,
    "ip":"0"
}

def connect(ip, obj):
    obj["ip"] = ip
    obj["connected"] = True

def disconnect(obj):
    obj["connected"] = False

def is_connected(obj):
    return obj["connected"]

Light = {
    "parent":["Device"],
    "brightness":0
}

def describe_device(obj):
    if "brightness" in obj:
        return f'The device {obj["name"]} is {obj["status"]}, located at {obj["location"]} and has a base power of {obj["base_power"]}'
    elif "target_temperature" in obj:
        return f'The {obj["name"]} is located in the {obj["location"]}, is currently {obj["status"]}, and is currently set to {obj["target_temperature"]} in an {obj["room_temperature"]} degree room. It is currently connected to server {obj["ip"]}'
    return f'The {obj["name"]} is located in the {obj["location"]}, is currently {obj["status"]}, and is currently set to {obj["brightness"]}% brightness.'

Thermostat = {
    "parent":["Device","Connectable"],
    "target_temperature":0,
    "room_temperature":0,
}
def get_power_consumption(obj):
    if "brightness" in obj:
        return round(obj["base_power"] * (obj["brightness"] / 100))
    elif "target_temperature" in obj:
        return obj["base_power"]*abs(obj["target_temperature"]-obj["room_temperature"])
    return obj["base_power"]

def set_target_temperature(obj, value):
    obj["target_temperature"] = value

def get_target_temperature(obj):
    if "target_temperature" in obj:
        return obj["target_temperature"]

