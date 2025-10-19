import smart_house


def test_connected():
    pass

def test_get_power_consumption():
    pass

def test_get_target_temperature():
    pass


def run_tests():
    test_results = {"pass":0, "fail":0, "error":0}

    for (name, test) in globals().items():
        if not name.startswith("test_"):
            continue
        try:
            test()
            test_results["pass"] += 1
        except AssertionError:
            test_results["fail"] += 1
        except Exception:
            test_results["error"] += 1
    print(f"pass {test_results['pass']}")
    print(f"fail {test_results['fail']}")
    print(f"error {test_results['error']}")
