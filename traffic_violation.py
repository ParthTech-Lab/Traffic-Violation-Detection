def check_violation(speed, signal):
    if speed > 60 and signal == "RED":
        return "Traffic Violation"
    else:
        return "No Violation"


vehicles = [
    {"speed": 45, "signal": "GREEN"},
    {"speed": 80, "signal": "RED"},
    {"speed": 50, "signal": "GREEN"},
    {"speed": 90, "signal": "RED"}
]

for v in vehicles:
    result = check_violation(v["speed"], v["signal"])
    print("Speed:", v["speed"], "| Signal:", v["signal"], "->", result)