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

def make(cls, *args, **kwargs):
    obj = {k: v for k, v in cls.items() if not k.startswith("_")}
    for parent in cls.get("parent", []):
        obj.update({k: v for k, v in parent.items() if not k.startswith("_") and k not in obj})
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
    "ip": None, 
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
    if obj["_class"] not in [Camera, Thermostat]:
        raise ValueError(f"{obj['_class']} is not connectable")
    obj["ip"] = ip
    obj["connected"] = True

def disconnect(obj):
    if obj["_class"] not in [Camera, Thermostat]:
        raise ValueError(f"{obj['_class']} is not connectable")
    obj["ip"] = ""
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


def smart_house_management_new(search_room = None, search_type = None):
    if search_room:
        if not isinstance(search_room, str):
            raise TypeError
    if search_type:
        if not isinstance(search_type, str):
            raise TypeError
    return {
        "search_room": search_room,
        "search_type": search_type,
        "_class": SmartHouseManagement
    }

def calculate_total_power_consumption(search_type=None, search_room=None):
    if search_type != None and not isinstance(search_type, str):
        raise TypeError("The type of the device must be a string!")
    if search_room != None and not isinstance(search_room, str):
        raise TypeError("The room must be a string!")
    
    all_devices = []
    for k,v in globals().items():
        if isinstance(v, dict) and not k[0].isupper() and "_class" in v:
            all_devices.append(v)

    total_power_consumption = 0
    for obj in all_devices:
        if (obj["_class"]["_classname"] == search_type or search_type == None) and (obj["location"] == search_room or search_room == None):
            total_power_consumption += get_power_consumption(obj)
    return total_power_consumption

def get_all_device_description(search_type = None, search_room = None):
    descriptions = []
    all_devices = []
    for k,v in globals().items():
        if isinstance(v, dict) and not k[0].isupper() and not k.startswith("_") and "_class" in v:
            all_devices.append(v)
    for obj in all_devices:
        if (obj["_class"]["_classname"] == search_type or search_type == None) and (obj["location"] == search_room or search_room == None):
            descriptions.append(describe_device(obj))
    return "\n".join(descriptions)

def get_all_connected_devices(ip=None):
    all_devices = []
    for k,v in globals().items():
        if isinstance(v, dict) and not k[0].isupper() and "_class" in v:
            all_devices.append(v)
    total_power_consumption = 0
    for obj in all_devices:
        if obj["_class"]["_classname"] == "Camera" or obj["_class"]["_classname"] == "Thermostat":
            if ip == None and is_connected(obj) == True and obj["status"] == "on": 
                print(describe_device(obj))
                total_power_consumption += get_power_consumption(obj)
            else:
                if obj["ip"] == ip and is_connected(obj) == True and obj["status"] == "on":
                    print(describe_device(obj))
                    total_power_consumption += get_power_consumption(obj)
    return total_power_consumption

SmartHouseManagement = {
    "_classname": "SmartHouseManagement",
    "_new": smart_house_management_new,
    "calculate_total_power_consumption": calculate_total_power_consumption,
    "get_all_device_description": get_all_device_description,
    "get_all_connected_devices": get_all_connected_devices,
}


    
#all call tests
# bathroom_thermostat = make(Thermostat, "Towel Thermostat", "Kitchen", 1200, "on", 18, 24, "1.1")
# living_room_camera = make(Camera, "New RGB Camera", "Living Room", 500, "on", 8, "1.1")
# kitchen_light = make(Light, "Stove LED", "Kitchen", 400, "on", 60)
# bedroom_light = make(Light, "Nightstandlamp", "Bedroom", 200, "on", 40)
# kitchen_light_2 = make(Light, "Sink Lamp", "Kitchen", 400, "on", 60)
# device_1 = make(Device, "Random Device","Bedroom", 20, "on")


# connect("1.1", bathroom_thermostat)
# print(is_connected(bathroom_thermostat))
# connect("1.1", living_room_camera)
# print(get_all_connected_devices("1.1"))

# print(calculate_total_power_consumption("Light", "Kitchen"))
# get_all_device_description("Light", "Kitchen")

# print(describe_device(bathroom_thermostat))
# print(describe_device(living_room_camera))
# print(describe_device(kitchen_light))
# print(describe_device(device_1))


# toggle_status(kitchen_light)
# print(describe_device(kitchen_light))

# connect(0, living_room_camera)
# print(describe_device(living_room_camera))

# print(get_power_consumption(kitchen_light))
# toggle_status(kitchen_light)
# print(get_power_consumption(kitchen_light))
# print(get_power_consumption(living_room_camera))
# print(get_power_consumption(bathroom_thermostat))
# print(get_power_consumption(device_1))

# set_target_temperature(bathroom_thermostat, 19)
# print(get_target_temperature(bathroom_thermostat))
# #print(search_type("Device"))
# #print(search_room("Kitchen"))

# print(describe_device(kitchen_light))
# print(get_all_device_description("Light", "Kitchen"))