"""Smoke & schema evaluation script for Neural-1-Verify."""

import json
import sys
from inference import predict

SAMPLE_PROMPT = 'Claim: Dhaka is the capital and largest city of Bangladesh.\nEvidence: Dhaka is the capital city of Bangladesh and its economic, political, and cultural center.'
JSON_MODE = False


def main():
    output = predict(SAMPLE_PROMPT).strip()
    print("Output:", output)
    assert len(output) > 0, "Empty model output"
    assert "<think>" not in output, "Unexpected <think> tag in output"
    if JSON_MODE:
        parsed = json.loads(output)
        print("Valid JSON parsed:", type(parsed).__name__)
    print("PASS: Neural-1-Verify evaluation succeeded.")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print("FAIL:", exc, file=sys.stderr)
        sys.exit(1)
