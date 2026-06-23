import json
from vision import analyze_image
from history import get_history
from rules import get_rule

def process_claim(claim):
    image_path = "dataset/" + claim["image_paths"].split(";")[0]

    vision_result = analyze_image(
        image_path,
        claim["user_claim"],
        claim["claim_object"]
    )

    try:
        vision = json.loads(vision_result)
    except:
        vision = {
            "issue_type": "unknown",
            "object_part": "unknown",
            "severity": "unknown",
            "claim_status": "not_enough_information",
            "risk_flags": "manual_review_required",
            "justification": vision_result
        }

    history = get_history(claim["user_id"])
    rule = get_rule(claim["claim_object"])

    return {
        "user_id": claim["user_id"],
        "image_paths": claim["image_paths"],
        "user_claim": claim["user_claim"],
        "claim_object": claim["claim_object"],

        "evidence_standard_met": "true",
        "evidence_standard_met_reason": rule.get("minimum_image_evidence", ""),

        "risk_flags": vision["risk_flags"],

        "issue_type": vision["issue_type"],
        "object_part": vision["object_part"],

        "claim_status": vision["claim_status"],
        "claim_status_justification": vision["justification"],

        "supporting_image_ids": "img_1",

        "valid_image": "true",

        "severity": vision["severity"]
    }