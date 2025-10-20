# General description
This project implements a simplified smart home simulation system using Python dictionaries to represent devices and inheritance. It supports lights, thermostats, and cameras, along with a management module and a fully custom testing framework.
## Devices of the Smart House
The python dictionary Smart House enables the user to create different type of devices such as Lights, Cameras and Thermostats.
By entering the name, location, base power and status of a device the code can give you the amount of power your devices consume and give you a description of the device.
Depending on the kind of device, the code needs different information to calculate the power consumption and to get an accurate description. Lights need you to pass the brightness of your device, while Cameras are dependent on their resolution factor and Thermostat rely on their target and room temperature. In addition, there are specific functions that enable certain adjustabilities. Calling toggle_status() switches the status for a device from on to of or vice versa. Meanwhile set_temperature() sets the temperature for a Thermostat and get_temperature() gets the current temperature of the given Thermostat.
Camera and Thermostats are connectable to an ip adress, thus they inherit not only from Device but also from Connectable. This class saves whether the camera or thermostat is currently connected and if so, to which ip adress. To change that, simply call connect and enter to which ip adress you would like your object to be connected or use disconnect to free it from the ip adress. If you are unsure of the current status, use is_connected(). 
## Management of the smart house
To further increment the functionality of your devices, SmartHouseManagement helps you receive usefull information. Imagine this: the lights in the Kitchen start flickering so there must be something wrong with the power. Well luckily, you can use calculate_total_power_consumption() and pass the device type (in our POV Lights) and the room (in this case the Kitchen) or only one of them to calculate how much power all of the relevant devices consumes. With the same filters you can receive descriptions of all devices depending on their type and location using get_all_device_description(). For cameras and thermostats of a specific ip adress the description and the total power consumption can be computed. But calling get_all_connected_devices() can also be called without an argument, in which case it simply gets the descriptopn and the total power consumption of all devices that are connected an on.

# Our implementation
## Devices of the Smart House
To actually use the Smart House, create an object that calls the make function with all relevant information. The make function creates a dictionary with all attributes of that class and their parents. There are only two levels of inheritence: the parents, Device and Thermostat and the children, Light, Camera and Thermostat. In this case, looping through the list of parents and adding their attributes to the dictionary of the object suffices. 

```python
def make(cls, *args, **kwargs):
    obj = {k: v for k, v in cls.items() if not k.startswith("_")}
    for parent in cls.get("parent", []):
        obj.update({k: v for k, v in parent.items() if not k.startswith("_") and k not in obj})
    obj.update(cls["_new"](*args, **kwargs))
    obj["_class"] = cls
    return obj
```
You can create an object with the following code.

```python
light = make(Light, "Ceiling Light", "Kitchen", 100, "on", 60)
```

If you plan on adding further inheritence classes, recursion will be needed in the make function.
To now actually add the information to the dictionary of the object, make calls the new function of the class. By doing so all thee relevant keys and variables are added to the object dictionary. Even variables that you didn't define explicitely are initialized with a default value. Now, the dictionary of your object is complete and looks like this:


The implementation of toggle_status, the connectable functions and the temperature functions are pretty straight forward. We added some checks to make sure, that functions that are bound to a specific class, are not called from object of any other classes.
Meanwhile the describe function returns different descriptions based on the class and on certain variables of the objects. Therefore if statements filter out the right description. If the object is simply of the class Device it returns the last return statement in line 140. The same rules apply to the get_power_consumption function. 

## Management of the smart house
For simplicity and understandabilitly the three get all devices functions currently loop once through the globals to accumulate all devices and then loops through that list to filter out the relevant devices. Of course, the second for loop can be left out by merged into the first using the if statement.

```python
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
```

Another possibility we encourage you to implement is to create a new function that gets all devices so the first for loop can be skipped for all three functions. 
As said, the if statement of that loop, filters out all devices. This is done by checking whether the value of the current object in the dictionary is a dictionary itself, making sure that it is not the class itself by checking whether the first character is capital and ensuring that there is "_class" in the dictionary. 
The if statement in the second for loop goes through all possible combinations of what arguments where passed, to filter out the right objects.

```python
if isinstance(v, dict) and not k[0].isupper() and not k.startswith("_") and "_class" in v:
```
Meanwhile, the connected devices function has an extra if and else statement to differenciate if an ip adress was passed or not. These two statements can be merged into one by putting instead og ip == None, (ip == None or obj["ip"] == ip). However we chose not to do that to guard some readability. 
## Testing the Smart House

### Custom Testing Framework
The project includes a fully custom testing framework implemented in **`test_smart_house.py`**.  
It does **not** use `pytest`, `unittest`, or any external testing libraries — all logic is self-contained and runs with plain Python 3.

### Structure
Each test function follows the pattern:
```python
def test_example(ctx):
    dev = ctx["light"]
    m.toggle_status(dev)
    assert dev["status"] == "off"
```
Every test that starts with test_ is automatically discovered by run_tests().

Test Runner Features
- Automatic test discovery — finds all test_* functions dynamically.
- Setup and teardown — setUp() creates a fresh context (ctx) containing new devices before each test; tearDown() clears them afterwards to avoid cross-contamination.
- Timing measurement — each test’s runtime is displayed in seconds.
- Pass / Fail / Error tracking — results are counted and printed at the end.
- Command-line options:
- --verbose lists non-callable variables starting with test_.
- --select <pattern> runs only tests whose names contain the pattern.

```bash
python test_smart_house.py --verbose
python test_smart_house.py --select light
```

The suite covers:
- All device types (Light, Camera, Thermostat)
- Connection functions (connect, disconnect, is_connected)
- Status toggle and power consumption calculation
- SmartHouseManagement functions (total power, descriptions, connected devices)
- Error handling for invalid connections (e.g., Light cannot connect)

Each test runs independently with all objects newly initialized.

# Requirements/Recommendations
To run and edit this code python must be installed on your computer. This can be done on this website https://www.python.org/downloads/
We also recommend you to use VSStudioCode on https://www.python.org/downloads/ since it personally facilitates our coding experience although you can easily work wothout it. 
If you ever need clarification on the code, Python Tutor https://pythontutor.com/ helps you visualize the layers, structure and objects of that. Otherwise imort pprint and call pprint.pprint(globals()) to get a good view of all gloabl objects in the code.
## Support
While the internet offers a lot of great chatrooms a support you are always welcome to write us an email at marthaannerose.vonholly@gmail.com
## Authors and acknowledgment
The idea and detailed structure is owed to  Prof. Dr. Alberto Bacchelli and Fotios Alexandridis. Alot of insperation and knowledge behind it originates from Software Design by Example by Greg Wilson (https://third-bit.com/sdxpy/).

This code is brought to you by Manuel Baur, Moritz Davinghausen and Martha von Holly. 