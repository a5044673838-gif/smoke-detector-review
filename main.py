"""Smoke Detector Restaurant Review entry.

Why this line works: the detector is the only witness that literally
screams at the cooking, so turning its alarm into a scathing one-star
restaurant review makes the critique instant and visual — burnt toast,
a pan left smoking, and a critic who never asked to be there.
"""

import os

ENTRY = (
    "One star: the chef cremated the garlic bread, smoked out the kitchen, "
    "and made me scream through the entire tasting menu."
)


def main() -> None:
    assert ENTRY.strip(), "entry must not be empty"
    assert "\n" not in ENTRY, "entry must be one line"
    assert len(ENTRY) <= 180, f"entry too long: {len(ENTRY)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"{len(ENTRY)} characters")


if __name__ == "__main__":
    main()
