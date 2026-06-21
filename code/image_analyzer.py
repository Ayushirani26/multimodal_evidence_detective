import google.generativeai as genai
from PIL import Image
from dotenv import load_dotenv
from requirements_helper import get_requirement
import os

load_dotenv()

KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=KEY)

model = genai.GenerativeModel("gemini-2.0-flash")
def parse_response(text):

    data = {}
 
    for line in text.split("\n"):

        if ":" in line:
            key, value = line.split(":", 1)

            data[key.strip()] = value.strip()

    return data

def analyze_image(image_path, claim_object, user_claim):

    image = Image.open(image_path)

    requirement_text = get_requirement(claim_object)

    prompt = f"""
You are an insurance claim reviewer.

Object Type:
{claim_object}

User Claim:
{user_claim}

Minimum Evidence Requirements:
{requirement_text}

Return ONLY these fields. One line per field.

evidence_standard_met:
evidence_standard_met_reason:
risk_flags:
issue_type:
object_part:
claim_status:
claim_status_justification:
supporting_image_ids:
valid_image:
severity:

Do not add markdown.
Do not add explanations outside these fields.
"""

    response = model.generate_content(
        [prompt, image]
    )

    if not hasattr(response, "text"):
        return {}

    data = parse_response(response.text)

    status = data.get("claim_status", "").lower()

    if "support" in status or "approve" in status or "confirm" in status:
        data["claim_status"] = "supported"

    elif "reject" in status or "contradict" in status:
        data["claim_status"] = "contradicted"

    else:
        data["claim_status"] = "not_enough_information"

    issue = data.get("issue_type", "").lower()

    if "scratch" in issue or "scuff" in issue:
        data["issue_type"] = "scratch"

    elif "dent" in issue:
        data["issue_type"] = "dent"

    elif "crack" in issue:
        data["issue_type"] = "crack"

    elif "shatter" in issue:
        data["issue_type"] = "glass_shatter"

    elif "broken" in issue:
        data["issue_type"] = "broken_part"

    elif "missing" in issue:
        data["issue_type"] = "missing_part"

    elif "water" in issue:
        data["issue_type"] = "water_damage"

    elif "stain" in issue:
        data["issue_type"] = "stain"

    elif "torn" in issue:
        data["issue_type"] = "torn_packaging"

    elif "crushed" in issue:
        data["issue_type"] = "crushed_packaging"

    elif "no damage" in issue or issue == "":
        data["issue_type"] = "none"

    else:
        data["issue_type"] = "unknown"
        
    part = data.get("object_part", "").lower()
    
    if "front bumper" in part:
        data["object_part"] = "front_bumper"

    elif "rear bumper" in part:
        data["object_part"] = "rear_bumper"

    elif "door" in part:
        data["object_part"] = "door"

    elif "hood" in part:
        data["object_part"] = "hood"

    elif "windshield" in part:
        data["object_part"] = "windshield"

    elif "mirror" in part:
        data["object_part"] = "side_mirror"

    elif "headlight" in part:
        data["object_part"] = "headlight"

    elif "taillight" in part:
        data["object_part"] = "taillight"

    elif "fender" in part:
        data["object_part"] = "fender"

    elif "screen" in part:
        data["object_part"] = "screen"

    elif "keyboard" in part:
        data["object_part"] = "keyboard"

    elif "trackpad" in part:
        data["object_part"] = "trackpad"

    elif "hinge" in part:
        data["object_part"] = "hinge"

    elif "lid" in part:
        data["object_part"] = "lid"

    elif "corner" in part:
        data["object_part"] = "corner"

    elif "port" in part:
        data["object_part"] = "port"

    elif "box" in part:
        data["object_part"] = "box"

    elif "seal" in part:
        data["object_part"] = "seal"

    elif "label" in part:
        data["object_part"] = "label"

    elif "contents" in part:
        data["object_part"] = "contents"

    elif "quarter" in part:
        data["object_part"] = "quarter_panel"

    elif "body" in part:
        data["object_part"] = "body"

    elif "base" in part:
        data["object_part"] = "base"

    elif "package corner" in part:
        data["object_part"] = "package_corner"

    elif "package side" in part:
        data["object_part"] = "package_side"

    elif "item" in part:
        data["object_part"] = "item"

    else:
        data["object_part"] = "unknown"

    severity = data.get("severity", "").lower()

    if "high" in severity or "severe" in severity:
        data["severity"] = "high"

    elif "medium" in severity or "moderate" in severity:
        data["severity"] = "medium"

    elif "low" in severity or "minor" in severity:
        data["severity"] = "low"

    elif "none" in severity or "no damage" in severity:
        data["severity"] = "none"

    else:
        data["severity"] = "unknown"

    return data