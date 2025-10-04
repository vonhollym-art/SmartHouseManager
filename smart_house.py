import pprint

def device_new(*args, **kwargs):
    name, location, base_power, status, brightness = (list(args) + [None]*5)[:5]
    return {
        "name": name or "unnamed",
        "location": location or "unknown",
        "base_power": base_power or 0,
        "status": status or "off",
    }

def light_new(*args, **kwargs):
    name, location, base_power, status, brightness = (list(args) + [None]*5)[:5]
    return {
        "name": name or "unnamed",
        "location": location or "unknown",
        "base_power": base_power or 0,
        "status": status or "off",
    }

def thermostat_new(*args, **kwargs):
    name, location, base_power, status, target_temperature, room_temperature, ip, connected = (list(args) + [None]*8)[:8]
    return {
        "name": name or "unnamed",
        "location": location or "unknown",
        "base_power": base_power or 0,
        "status": status or "off",
        "target_temperature": target_temperature or 0,
        "room_temperature": room_temperature or 0,
        "ip": ip or 0,
        "connected": connected or False
    }

def camera_new(*args, **kwargs):
    name, location, base_power, status, target_temperature, room_temperature, ip, connected = (list(args) + [None]*8)[:8]
    return {
        "name": name or "unnamed",
        "location": location or "unknown",
        "base_power": base_power or 0,
        "status": status or "off",
        "resolution_factor": room_temperature or 0,
        "ip": ip or 0,
        "connected": connected or False
    }


def merge_parents(cls):
    obj = {}
    for parent in cls.get("parent", []):
        obj.update(merge_parents(parent))
        for k, v in parent.items():
            if not k.startswith("_") and k not in obj:
                obj[k] = v
    return obj

def make(cls, *args, **kwargs):
    obj = {k: v for k, v in cls.items() if not k.startswith("_")}
    obj.update(cls["_new"](*args, **kwargs))
    obj["_class"] = cls
    return obj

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
    "_new": device_new,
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
    "brightness":0,
    "_new": light_new,
}


def describe_device(obj):
    name = obj.get("name", "unnamed")
    status = obj.get("status", "unknown")
    location = obj.get("location", "unknown")
    base_power = obj.get("base_power", 0)

    if "brightness" in obj:
        brightness = obj.get("brightness", 0)
        return f'The device {name} is {status}, located at {location} and has a base power of {base_power} with brightness {brightness}%'
    elif "target_temperature" in obj:
        target_temp = obj.get("target_temperature", 0)
        room_temp = obj.get("room_temperature", 0)
        ip = obj.get("ip", "0")
        return f'The {name} is located in {location}, is currently {status}, set to {target_temp}°C in a {room_temp}°C room. Connected to server {ip}'

    return f'The {name} is located in {location}, status {status}, base power {base_power}'


Thermostat = {
    "parent":["Device","Connectable"],
    "target_temperature":0,
    "room_temperature":0,
    "_new": thermostat_new,
}
def get_power_consumption(obj):
    if "brightness" in obj:
        return round(obj["base_power"] * (obj["brightness"] / 100))
    elif "target_temperature" in obj:
        return obj["base_power"]*abs(obj["target_temperature"]-obj["room_temperature"])
    elif "resolution_factor" in obj:
        return obj["base_power"]* obj["resolution_factor"]
    elif "resolution_factor" in obj:
        if obj["resolution_factor"] < 5:
            resolution_level = "low" 
        elif obj["resolution_factor"] >= 10:
            resolution_level = "high"
        else:
            resolution_level = "medium"

        if obj["connected"] == True: 
            connected_status = "connected"
        else: 
            connected_status = "disconnected"

        return f"The {obj["name"]} is located in the {obj["location"]}, is currently {obj["status"]}, and is a {resolution_level} resolution sensor. It is currently {connected_status}."
    return obj["base_power"]

def set_target_temperature(obj, value):
    obj["target_temperature"] = value

def get_target_temperature(obj):
    if "target_temperature" in obj:
        return obj["target_temperature"]
Camera = {
    "parent": [Device, Connectable],
    "resolution_factor": "resolution_factor",
    "_new": camera_new
}

bathroom_thermostat = make(Thermostat, "Towel Thermostat", "Bathroom", 1200, "on", 18, 24, 123231)

print(describe_device(bathroom_thermostat))

living_room_camera = make(Camera, "New RGB Camera", "Living Room", 500, "on", 8)

print(describe_device(living_room_camera))