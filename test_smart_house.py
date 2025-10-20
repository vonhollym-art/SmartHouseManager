import smart_house as m
import time
import sys

test_var1 = "hans"
test_var2 = "peter"

def setUp():
    ctx = {}
    ctx["light"] = m.make(m.Light, "Ceiling Light", "Kitchen", 100, "on", 1)
    ctx["light2"] = m.make(m.Light, "Standing Pixar Lamp", "Kitchen", 100, "on", 1)
    ctx["thermostat"] = m.make(m.Thermostat, "Bathroom Thermostat", "Bathroom", 1200, "on", 24, 20, "10.0.0.5", False)
    ctx["thermostat2"] = m.make(m.Thermostat, "Kitchen Thermostat", "Kitchen", 1200, "on", 24, 20, "10.0.0.5", False)
    ctx["camera"] = m.make(m.Camera, "RGB Cam", "Living Room", 500, "on", 8, "10.0.0.8", True)

    m.light = ctx["light"]
    m.thermostat = ctx["thermostat"]
    m.thermostat2 = ctx["thermostat2"]
    m.camera = ctx["camera"]
    m.light2 = ctx["light2"]
    return ctx

def tearDown(ctx):
    for k in ("light", "light2", "thermostat", "thermostat2", "camera"):
        ctx[k].clear()
    m.light = {}
    m.light2 = {}
    m.thermostat = {}
    m.thermostat2 = {}
    m.camera = {}

# --- light ---
def test_light_toggle_status(ctx):
    dev = ctx["light"]

    dev["status"] = "on"
    m.toggle_status(dev)
    assert dev["status"] == "off"

    dev["status"] = "off"
    m.toggle_status(dev)
    assert dev["status"] == "on"


def test_light_name(ctx):
    dev = ctx["light"]
    assert dev["name"] == "Ceiling Light"
    

def test_light_location(ctx):
    dev = ctx["light"]
    assert dev["location"] == "Kitchen"

def test_light_description(ctx):
    dev = ctx["light"]
    desc = m.describe_device(dev)
    assert "Ceiling Light" in desc

def test_light_base_power(ctx):
    dev = ctx["light"]
    assert dev["base_power"] == 100

def test_light_brightness(ctx):
    dev = ctx["light"]
    assert dev["brightness"] == 1

def test_light_classname(ctx):
    dev = ctx["light"]
    assert dev["_class"]["_classname"] == "Light"

def test_light_get_power_consumption(ctx):
    dev = ctx["light"]
    assert m.get_power_consumption(dev) == 1

def test_light_connect_raises(ctx):
    dev = ctx["light"]
    try:
        m.connect("10.0.0.5", dev)
    except ValueError:
        pass
    else:
        assert False

def test_light_disconnected(ctx):
    dev = ctx["light"]
    try:
        m.disconnect(dev)
    except ValueError:
        pass
    else:
        assert False

def test_light_isconnected(ctx):
    dev = ctx["light"]
    try:
        m.is_connected(dev)
    except KeyError:
        pass
    else:
        assert False



# --- thermostat ---
def test_thermostat_toggle_status(ctx):
    dev = ctx["thermostat"]

    dev["status"] = "on"
    m.toggle_status(dev)
    assert dev["status"] == "off"

    dev["status"] = "off"
    m.toggle_status(dev)
    assert dev["status"] == "on"

def test_thermostat_name(ctx):
    dev = ctx["thermostat"]
    assert dev["name"] == "Bathroom Thermostat"

def test_thermostat_location(ctx):
    dev = ctx["thermostat"]
    assert dev["location"] == "Bathroom"

def test_thermostat_description(ctx):
    dev = ctx["thermostat"]
    desc = m.describe_device(dev)
    assert "Bathroom Thermostat" in desc

def test_thermostat_base_power(ctx):
    dev = ctx["thermostat"]
    assert dev["base_power"] == 1200

def test_thermostat_target_temperature(ctx):
    dev = ctx["thermostat"]
    assert dev["target_temperature"] == 24

def test_thermostat_room_temperature(ctx):
    dev = ctx["thermostat"]
    assert dev["room_temperature"] == 20

def test_thermostat_2_ip(ctx):
    dev = ctx["thermostat2"]
    assert dev["ip"] == "10.0.0.5"

def test_thermostat_ip(ctx):
    dev = ctx["thermostat"]
    assert dev["ip"] == "10.0.0.5"

def test_thermostat_classname(ctx):
    dev = ctx["thermostat"]
    assert dev["_class"]["_classname"] == "Thermostat"

def test_thermostat_get_power_consumption(ctx):
    dev = ctx["thermostat"]
    assert m.get_power_consumption(dev) == 4800

def test_thermostat_set_target_temperature(ctx):
    dev = ctx["thermostat"]
    m.set_target_temperature(dev, 100)
    assert dev["target_temperature"] == 100

def test_thermostat_get_target_temperature(ctx):
    dev = ctx["thermostat"]
    assert m.get_target_temperature(dev) == 24
    m.set_target_temperature(dev, 100)
    assert m.get_target_temperature(dev) == 100

def test_thermostat_connect(ctx):
    dev = ctx["thermostat"]
    m.connect("10.0.0.5", dev)
    assert dev["ip"] == "10.0.0.5"
    assert dev["connected"] == True

def test_thermostat_disconnect(ctx):
    dev = ctx["thermostat"]
    m.disconnect(dev)
    assert dev["connected"] == False

def test_thermostat_isconnected(ctx):
    dev = ctx["thermostat"]
    m.connect("10.0.0.5", dev)
    assert m.is_connected(dev) 


# --- camera ---
def test_camera_toggle_status(ctx):
    dev = ctx["camera"]

    dev["status"] = "on"
    m.toggle_status(dev)
    assert dev["status"] == "off"

    dev["status"] = "off"
    m.toggle_status(dev)
    assert dev["status"] == "on"


def test_camera_name(ctx):
    dev = ctx["camera"]
    assert dev["name"] == "RGB Cam"
    

def test_camera_location(ctx):
    dev = ctx["camera"]
    assert dev["location"] == "Living Room"

def test_camera_description(ctx):
    dev = ctx["camera"]
    desc = m.describe_device(dev)
    assert "RGB Cam" in desc

def test_camera_base_power(ctx):
    dev = ctx["camera"]
    assert dev["base_power"] == 500

def test_camera_resolution_factor(ctx):
    dev = ctx["camera"]
    assert dev["resolution_factor"] == 8

def test_camera_classname(ctx):
    dev = ctx["camera"]
    assert dev["_class"]["_classname"] == "Camera"

def test_camera_get_power_consumption(ctx):
    dev = ctx["camera"]
    assert m.get_power_consumption(dev) == 4000

def test_camera_connect(ctx):
    dev = ctx["camera"]
    m.connect("10.0.0.5", dev)
    assert dev["ip"] == "10.0.0.5"
    assert dev["connected"]

def test_camera_disconnect(ctx):
    dev = ctx["camera"]
    m.disconnect(dev)
    assert dev["connected"] == False

def test_camera_isconnected(ctx):
    dev = ctx["camera"]
    assert m.is_connected(dev) 


def test_connected(ctx):
    dev = ctx["thermostat"]
    m.disconnect(dev)
    assert not m.is_connected(dev)
    m.connect("1.2.3.4", dev)
    assert m.is_connected(dev)

def test_get_power_consumption(ctx):
    light = ctx["light"]
    expected = round(light["base_power"] * (light["brightness"] / 100))
    assert m.get_power_consumption(light) == expected

def test_get_target_temperature(ctx):
    dev = ctx["thermostat"]
    m.set_target_temperature(dev, 19)
    assert m.get_target_temperature(dev) == 19

def test_total_power_consumption():
    assert m.calculate_total_power_consumption("Light", "Kitchen") == 2

def test_get_all_device_description(ctx):
    dev1_desc = m.describe_device(ctx["light"])
    dev2_desc = m.describe_device(ctx["light2"])

    got = m.get_all_device_description("Light", "Kitchen").split("\n")

    assert dev1_desc in got
    assert dev2_desc in got

def test_get_all_connected_devices(ctx):
    dev = ctx["thermostat"]
    dev2 = ctx["thermostat2"]

    assert m.get_all_connected_devices("10.0.0.5") == 0
    m.connect("10.0.0.5", dev)
    m.connect("10.0.0.5", dev2)
    assert m.get_all_connected_devices("10.0.0.5") > 0

def test_smart_home_management_creation():
    obj = m.smart_house_management_new("Kitchen", "Light")
    assert obj["search_room"] == "Kitchen"
    assert obj["search_type"] == "Light"
    assert obj["_class"]["_classname"] == "SmartHouseManagement"

def test_smart_home_management_defaults():
    obj = m.smart_house_management_new()
    assert obj["search_room"] is None
    assert obj["search_type"] is None



# --- run_tests ---

def run_tests(verbose=False, select=None):
    results = {"pass": 0, "fail": 0, "error": 0}
    test_vars = []

    items = sorted(list(globals().items()), key=lambda kv: kv[0])

    for name, obj in items:
        if not name.startswith("test_"):
            continue

        if callable(obj):
            if select and select.lower() not in name.lower():
                continue

            ctx = setUp()
            start = time.perf_counter()
            try:
                if getattr(obj, "__code__", None) and obj.__code__.co_argcount >= 1:
                    obj(ctx)
                else:
                    obj()
                results["pass"] += 1
                print(f"{name} passed")
            except AssertionError as e:
                results["fail"] += 1
                print(f"{name} failed: {e}")
            except Exception as e:
                results["error"] += 1
                print(f"{name} error: {e}")
            finally:
                dur = time.perf_counter() - start
                print(f"Time elapsed: {dur:.6f} seconds\n")
                tearDown(ctx)
        else:
            test_vars.append(name)

    if verbose:
        print("Variables starting with 'test_' but not functions:", test_vars)

    print(f"pass {results['pass']}")
    print(f"fail {results['fail']}")
    print(f"error {results['error']}")

if __name__ == "__main__":
    verbose = "--verbose" in sys.argv

    select = None
    if "--select" in sys.argv:
        i = sys.argv.index("--select")
        if i + 1 < len(sys.argv):
            select = sys.argv[i + 1]
        else:
            print("Warning: --select given but no pattern provided; ignoring")

    run_tests(verbose=verbose, select=select)