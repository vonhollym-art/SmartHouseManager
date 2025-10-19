import pprint
def device_new(name = "unnamed", location = "unknown", base_power = 0, status = "off"):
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
    "status": "off",
    "_classname": "Device",
    "_new": device_new,
}

Connectable = {
    "_classname": "Connectable",
    "connected": False,
    "ip":"0",
    "parent": []
}

Camera = {
    "parent": [Device, Connectable],
    "resolution_factor": 0,
    "_classname": "Camera",
    "_new": camera_new,
}

Light = {
    "parent":[Device],
    "brightness": 0,
    "_classname": "Light",
    "_new": light_new,
}

Thermostat = {
    "parent":[Device,  Connectable],
    "target_temperature": 0,
    "room_temperature": 0,
    "_classname": "Thermostat",
    "_new": thermostat_new,
}


def toggle_status(device):
    if device["status"] == "on":
        device["status"] = "off"
    device["status"] = "on"

def connect(ip, obj):
    obj["ip"] = ip
    obj["connected"] = True

def disconnect(obj):
    obj["connected"] = False

def is_connected(obj):
    return obj["connected"]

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

def get_power_consumption(obj):
    if "brightness" in obj:
        return round(obj["base_power"] * (obj["brightness"] / 100))
    elif "target_temperature" in obj:
        return obj["base_power"] * abs(obj["target_temperature"] - obj["room_temperature"])
    elif "resolution_factor" in obj and "connected" not in obj:
        return obj["base_power"] * obj["resolution_factor"]
    elif "resolution_factor" in obj and "connected" in obj:
        if obj["resolution_factor"] < 5:
            resolution_level = "low"
        elif obj["resolution_factor"] >= 10:
            resolution_level = "high"
        else:
            resolution_level = "medium"

        connected_status = "connected" if obj["connected"] else "disconnected"
        return (
            f'The {obj["name"]} is located in the {obj["location"]}, is currently {obj["status"]}, '
            f'and is a {resolution_level} resolution sensor. It is currently {connected_status}.'
        )
    return obj["base_power"]


def set_target_temperature(obj, value):
    obj["target_temperature"] = value

def get_target_temperature(obj):
    if "target_temperature" in obj:
        return obj["target_temperature"]

SmartHouseManagement = {}

def search_type(device_subclass):
    if device_subclass not in globals():
        raise NameError(f"{device_subclass} is not a class")
    total_power_consumption = 0
    for k,v in globals().items(): 
        if isinstance(v, dict) and k[0].isupper() == False and "_classname" in v:
            #pprint.pprint(k)
            if v["_classname"] == device_subclass: #readme: get instead of v[] bc it automatically checks if key exists in dictionary 
                #pprint.pprint(k)
                total_power_consumption += get_power_consumption(v)
                print(describe_device(v))
            elif v.get("parent") != None: #readme: gets description and pwerconsumption not only for objects of that class but also objects of their children
                for p in v["parent"]: #readme: this way if deeper inheritence were to be implemented no changes are needed
                    if p["_classname"] == device_subclass:
                        total_power_consumption += get_power_consumption(v)
                        print(describe_device(v))
                    break #else the description would be duplicate and the total powerconsumption too high
    return f"The Total power consumption of all Devices of class {device_subclass} is {total_power_consumption}."

"""def search_type(device_subclass):
    if device_subclass not in globals():
        raise NameError(f"{device_subclass} is not a class")
    total_power_consumption = 0
    for k, v in globals().items(): 
        if isinstance(v, dict) and v.get("_classname") == device_subclass and not k[0].isupper(): 
            total_power_consumption += get_power_consumption(v)
            print(describe_device(v))
    return f"The total power consumption of all Devices of class {device_subclass} is {total_power_consumption}."
"""
def search_room(room):
    total_power_consumption = 0
    for k,v in globals().items(): 
        if isinstance(v, dict) and k[0].isupper() == False and "location" in v:
            if v["location"] == room: 
                total_power_consumption += get_power_consumption(v)
                print(describe_device(v))
    return f"The Total power consumption of all Devices in the {room} is {total_power_consumption}."

print(search_type("Light"))
print(search_room("Kitchen"))
#pprint.pprint(globals())

bathroom_thermostat = make(Thermostat, "Towel Thermostat", "Bathroom", 1200, "on", 18, 24, 123231)

print(describe_device(bathroom_thermostat))

living_room_camera = make(Camera, "New RGB Camera", "Living Room", 500, "on", 8)
    
print(describe_device(living_room_camera))