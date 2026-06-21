def extract_claim(user_claim):
    text = user_claim.lower()

    issue_type = "unknown"
    object_part = "unknown"

    issue_keywords = {
        "dent": "dent",
        "scratch": "scratch",
        "crack": "crack",
        "broken": "broken_part",
        "shatter": "glass_shatter",
        "water": "water_damage",
        "stain": "stain",
        "torn": "torn_packaging",
        "crushed": "crushed_packaging"
    }

    for key, value in issue_keywords.items():
        if key in text: 
            issue_type = value
            break

    part_keywords = {
        "front bumper": "front_bumper",
        "rear bumper": "rear_bumper",
        "door": "door",
        "windshield": "windshield",
        "headlight": "headlight",
        "screen": "screen",
        "keyboard": "keyboard",
        "hinge": "hinge",
        "corner": "corner",
        "trackpad": "trackpad",
        "seal": "seal",
        "contents": "contents",
        "package side": "package_side",
        "package corner": "package_corner"
    }

    for key, value in part_keywords.items():
        if key in text:
            object_part = value
            break

    return issue_type, object_part