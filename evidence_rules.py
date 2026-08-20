import re


ROOT_CAUSE_EVIDENCE_RULES = {

    "Speaker Problems": {

        "positive": [
            r"\bspeaker\b.*\b(low|quiet|weak|bad|poor)\b",
            r"\b(low|quiet|weak|bad|poor)\b.*\bspeaker\b",
            r"\bspeaker\b.*\b(not working|doesn't work|does not work|stopped working|failed)\b",
            r"\bsound\b.*\b(low|quiet|weak|bad|poor)\b",
            r"\baudio\b.*\b(low|quiet|weak|bad|poor)\b",
            r"\bno sound\b",
            r"\bno audio\b",
            r"\bspeaker failure\b",
            r"\bspeaker problem\b",
            r"\bspeaker issue\b",
            r"\bspeaker stopped\b",
            r"\bspeaker crackles\b",
            r"\bspeaker.*\bcrackling\b",
            r"\bsound.*\bcrackling\b",
            r"\baudio.*\bdistortion\b"
        ],

        "negative": [
            r"\bbluetooth speaker\b",
            r"\bspeaker like\b",
            r"\bspeaker compared\b",
            r"\bspeaker comparison\b",
            r"\bnot a speaker\b",
            r"\bisn't a speaker\b"
        ]
    },


   "Bluetooth Problems": {

    "positive": [

        # Bluetooth disconnects / drops
        r"\bbluetooth\b.*\b(disconnect|disconnects|disconnected|disconnecting|dropping|drops)\b",

        # Reverse word order: "disconnect Bluetooth"
        r"\b(disconnect|disconnects|disconnected|disconnecting|drop|drops|dropped|dropping)\b.*\bbluetooth\b",

        # Bluetooth will not reconnect
        r"\bbluetooth\b.*\b(reconnect|reconnecting|reconnects|reconnected)\b",
        r"\bbluetooth\b.*\b(won't|wont|will not|can't|cannot|doesn't|does not)\b.*\breconnect\b",

        # Bluetooth not working
        r"\bbluetooth\b.*\b(not working|doesn't work|does not work)\b",

        # Bluetooth connection failures
        r"\bbluetooth\b.*\b(won't connect|wont connect|will not connect|can't connect|cannot connect)\b",

        # Bluetooth pairing failures
        r"\bbluetooth\b.*\b(won't pair|wont pair|will not pair|can't pair|cannot pair)\b",

        # Explicit Bluetooth problems
        r"\bbluetooth\b.*\b(pairing failed|connection problem|connection issue)\b",

        # Bluetooth connection failures
        r"\bbluetooth connection\b.*\b(fail|failed|failure|problem|issue|drops|dropping|disconnect)\b"
    ],

    "negative": [
        # Merely mentioning that the product is/isn't a Bluetooth speaker
        r"\b(isn't|is not|not a)\s+bluetooth\s+speaker\b",
        r"\bbluetooth\s+speaker\b.*\b(first generation|second generation|compared|comparison)\b"
    ]
},

    "Poor Image Quality": {

        "positive": [
            r"\bpoor image quality\b",
            r"\bbad image quality\b",
            r"\bpoor picture\b",
            r"\bbad picture\b",
            r"\bblurry image\b",
            r"\bblurry picture\b",
            r"\bimage\b.*\bblurry\b",
            r"\bpicture\b.*\bblurry\b",
            r"\bpoor video quality\b",
            r"\bbad video quality\b",
            r"\bcamera quality\b.*\bpoor\b",
            r"\bcamera quality\b.*\bbad\b"
        ],

        "negative": []
    },


    "Early Failure": {

        "positive": [
            r"\bstopped working\b.*\b(after|in)\b",
            r"\bfailed\b.*\b(after|in)\b",
            r"\bbroke\b.*\b(after|in)\b",
            r"\bdidn't last\b",
            r"\bdid not last\b",
            r"\blast(?:ed)? only\b",
            r"\bworked\b.*\b(for|only)\b.*\b(day|days|week|weeks|month|months)\b",
            r"\bdied\b.*\b(after|in)\b",
            r"\bwent offline\b.*\b(after|in)\b",
            r"\bfailure\b.*\b(after|in)\b"
        ],

        "negative": []
    },


    "Update Failure": {

        "positive": [
            r"\bupdate\b.*\bfailed\b",
            r"\bupdate failure\b",
            r"\bupdate\b.*\b(won't|wont|can't|cannot)\b",
            r"\bupdate\b.*\bdoesn't work\b",
            r"\bupdate\b.*\bdid not work\b",
            r"\bfirmware update\b.*\bfailed\b",
            r"\bsoftware update\b.*\bfailed\b"
        ],

        "negative": []
    },


    "Distortion / Noise": {

        "positive": [
            r"\bsound\b.*\bdistort",
            r"\baudio\b.*\bdistort",
            r"\bdistorted sound\b",
            r"\bdistorted audio\b",
            r"\bsound\b.*\bcrackling\b",
            r"\baudio\b.*\bcrackling\b",
            r"\bcrackling sound\b",
            r"\bcrackling audio\b",
            r"\bstatic noise\b",
            r"\bstatic sound\b",
            r"\baudio noise\b",
            r"\bspeaker crackles\b"
        ],

        "negative": []
    }
}


def calculate_evidence_score(text, root_cause):

    text = str(text).lower()

    rules = ROOT_CAUSE_EVIDENCE_RULES.get(root_cause)

    if not rules:
        return 0

    positive_matches = []

    for pattern in rules["positive"]:
        if re.search(pattern, text):
            positive_matches.append(pattern)

    negative_matches = []

    for pattern in rules["negative"]:
        if re.search(pattern, text):
            negative_matches.append(pattern)

    score = len(positive_matches) - len(negative_matches)

    return max(score, 0)


def is_valid_root_cause_evidence(text, root_cause):

    score = calculate_evidence_score(
        text,
        root_cause
    )

    return score > 0


# ---------------------------------------------------------
# TEST CASES
# ---------------------------------------------------------

tests = [

    "The speaker is very low and the sound quality is terrible.",

    "Amazing product but isn't a bluetooth speaker like the first generation.",

    "The speaker stopped working after two weeks.",

    "Bluetooth keeps disconnecting from my phone.",

    "The picture is very blurry at night.",

    "The camera quality is poor.",

    "The device failed after one month.",

    "The software update failed completely.",

    "The speaker has terrible crackling and distortion."
    "if I disconnect Bluetooth on my phone it WILL NOT reconnect again unless I unplug the Echo Auto.",
]


root_causes = [
    "Speaker Problems",
    "Bluetooth Problems",
    "Early Failure",
    "Poor Image Quality",
    "Update Failure",
    "Distortion / Noise"
]


print("=" * 70)
print("ROOT-CAUSE EVIDENCE ENGINE TEST")
print("=" * 70)


for text in tests:

    print("\nReview:")
    print(text)

    print("\nDetected evidence:")

    found = False

    for root_cause in root_causes:

        score = calculate_evidence_score(
            text,
            root_cause
        )

        if score > 0:

            print(
                f"  {root_cause}: "
                f"VALID (score={score})"
            )

            found = True

    if not found:
        print("  No root-cause evidence detected.")

    print("-" * 70)