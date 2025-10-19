def device_new(name = "unnamed", location = "unknown", base_power = 0, status = "off"):
    return {
        "name": name,
        "location": location,
        "base_power": base_power,
        "status": status,
    }

def light_new(name = "unnamed", location = "unknown", base_power = 0, status = "off", brightness = 0):
    return {
        "name": name,
        "location": location,
        "base_power": base_power,
        "status": status,
        "brightness": brightness
    }

def thermostat_new(name = "unnamed", location = "unknown", base_power = 0, status = "off", target_temperature = 0, room_temperature = 0, ip = None, connected = False): 
    #assumption that connected is False by default
    return {
        "name": name,
        "location": location,
        "base_power": base_power,
        "status": status,
        "target_temperature": target_temperature,
        "room_temperature": room_temperature,
        "ip": ip,
        "connected": connected
    }

def camera_new(name = "unnamed", location = "unknown", base_power = 0, status = "off", resolution_factor = 0, ip = None, connected = False):
    return {
        "name": name,
        "location": location,
        "base_power": base_power,
        "status": status,
        "resolution_factor": resolution_factor,
        "ip": ip,
        "connected": connected 
    }

def make(cls, *args, **kwargs): #might need recursion if deeper inheritance 
    obj = {k: v for k, v in cls.items() if not k.startswith("_")}
    for parent in cls["parent"]:
        obj.update({k: v for k, v in parent.items() if not k.startswith("_new") and k not in obj})
    obj.update(cls["_new"](*args, **kwargs))
    obj["_class"] = cls
    return obj


Device = {
    "name": "unnamed",
    "location": "unknown",
    "base_power": 0.0,
    "status": "off",
    "_classname": "Device",
    "_new": device_new,
    "parent": []
}

Connectable = {
    "_classname": "Connectable",
    "connected": False,
    "ip": None, #maybe make it NONE and then when a function takes the IP and raise Erro when called -> change too for _new function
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
    else:
        device["status"] = "on"

def connect(ip, obj):
    obj["ip"] = ip
    obj["connected"] = True

def disconnect(obj):
    obj["connected"] = False

def is_connected(obj):
    return obj["connected"]

def describe_device(obj):
    name = obj["name"]
    status = obj["status"]
    location = obj["location"]
    base_power = obj["base_power"]

    if "brightness" in obj:
        brightness = obj["brightness"]
        return f'The device {name} is {status}, located at {location} and has a base power of {base_power} with brightness {brightness}%'
    elif "target_temperature" in obj:
        target_temp = obj["target_temperature"]
        room_temp = obj["room_temperature"]
        ip = obj["ip"]
        return f'The {name} is located in {location}, is currently {status}, set to {target_temp}°C in a {room_temp}°C room. Connected to server {ip}'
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
        return f'The {obj["name"]} is located in the {obj["location"]}, is currently {obj["status"]}, and is a {resolution_level} resolution sensor. It is currently {connected_status}.'
    return f'The {name} is located in {location} with status {status} and base power {base_power}.'

def get_power_consumption(obj):
    if obj["status"] == "off":
        return 0 #f"{obj['name']} is turned off, thus the power consumption cannot be calculated."
    if "brightness" in obj:
        return round(obj["base_power"] * (obj["brightness"] / 100))
    elif "target_temperature" in obj:
        return obj["base_power"]*abs(obj["target_temperature"]-obj["room_temperature"])
    elif "resolution_factor" in obj:
        return obj["base_power"]* obj["resolution_factor"]
    return obj["base_power"]

def set_target_temperature(obj, value):
    obj["target_temperature"] = value

def get_target_temperature(obj):
    if "target_temperature" in obj:
        return obj["target_temperature"]

SmartHouseManagement = {
    "_classname": "SmartHouseManagement"
}

def search_type(device_subclass):
    if device_subclass not in globals():
        raise NameError(f"{device_subclass} is not a class")
    total_power_consumption = 0
    for k,v in globals().items(): 
        if isinstance(v, dict) and k[0].isupper() == False and "_class" in v:
            if v["_class"].get("_classname") == device_subclass: #still need to add case if parents == device_type
                total_power_consumption += get_power_consumption(v)
                print(describe_device(v))
            elif v.get("parent") != None: #readme: gets description and pwerconsumption not only for objects of that class but also objects of their children
                for p in v["parent"]: #readme: this way if deeper inheritence were to be implemented no changes are needed
                    if p["_classname"] == device_subclass:
                        total_power_consumption += get_power_consumption(v)
                        print(describe_device(v))
                    break #else the description would be duplicate and the total powerconsumption too high
    return f"The Total power consumption of all Devices of class {device_subclass} is {total_power_consumption}."

def search_room(room):
    total_power_consumption = 0
    for k,v in globals().items(): 
        if isinstance(v, dict) and k[0].isupper() == False and "location" in v:
            if v["location"] == room: 
                total_power_consumption += get_power_consumption(v)
                print(describe_device(v))
    return f"The Total power consumption of all Devices in the {room} is {total_power_consumption}."

def calculate_total_power_consumption(search_type=None, search_room=None):
    if search_type != None and not isinstance(search_type, str):
        raise TypeError("The type of the device must be a string!")
    if search_type not in globals():
        raise ValueError(f"{search_type} is not a deivce.")
    if search_room != None and not isinstance(search_room, str):
        raise TypeError("The room must be a string!")
    all_devices = []
    for k,v in globals().items():
        if isinstance(v, dict) and not k[0].isupper() and not k.startswith("_"):
            all_devices.append(v)
    total_power_consumption = 0
    for obj in all_devices:
        if obj["_classname"] == search_type:
            total_power_consumption += get_power_consumption(obj)
        elif obj["location"] == search_room:
            total_power_consumption += get_power_consumption(obj)
    return total_power_consumption
    
#all call tests
bathroom_thermostat = make(Thermostat, "Towel Thermostat", "Kitchen", 1200, "on", 18, 24, "123231")
living_room_camera = make(Camera, "New RGB Camera", "Living Room", 500, "on", 8)
kitchen_light = make(Light, "Stove LED", "Kitchen", 400, "on", 60)
bedroom_light = make(Light, "Nightstandlamp", "Bedroom", 200, "on", 40)
device_1 = make(Device, "Random Device","Bedroom", 20, "on")

print(describe_device(bathroom_thermostat))
print(describe_device(living_room_camera))
print(describe_device(kitchen_light))
print(describe_device(device_1))


toggle_status(kitchen_light)
print(describe_device(kitchen_light))

connect(0, living_room_camera)
print(describe_device(living_room_camera))

print(get_power_consumption(kitchen_light))
toggle_status(kitchen_light)
print(get_power_consumption(kitchen_light))
print(get_power_consumption(living_room_camera))
print(get_power_consumption(bathroom_thermostat))
print(get_power_consumption(device_1))

set_target_temperature(bathroom_thermostat, 19)
print(get_target_temperature(bathroom_thermostat))
print(search_type("Device"))
print(search_room("Kitchen"))
