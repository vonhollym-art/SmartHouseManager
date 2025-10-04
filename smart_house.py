Device = {
    "name": "name",
    "location": "location",
    "base_power": 0.0,
    "status": "on",
}

"""def get_power_consumption(device):
    if device["status"] == "on":
        return device["base_power"]
    raise ValueError("Device is not on")"""

def describe_device(device):
    return f'The device {device["name"]} is {device["status"]}, located at {device["location"]} and has a base power of {device["base_power"]}'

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

"""def get_power_consumption(obj):
    return round(obj(["base_power"]*(obj["brightness"]//100))"""

def describe_device(obj):
    return f'The {obj["name"]} is located in the {obj["location"]}, is currently {obj["status"]}, and is currently set to {obj["brightness"]}% brightness.'

Thermostat = {
    "parent":["Device","Connectable"],
    "target_temperature":0,
    "room_temperature":0,
}
def get_power_consumption(obj):
    if isinstance(obj, Light) in obj:  # light-specific
        return round(obj["base_power"] * (obj["brightness"] / 100))
    elif isinstance(obj, Thermostat) in obj:
        return obj["base_power"]*abs(obj["target_temperature")-obj["room_temperature"])
    else:  # general device
        return obj["base_power"]
