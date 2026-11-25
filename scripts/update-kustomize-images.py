
#!/usr/bin/env python3

import re
import sys
from pathlib import Path


KUSTOMIZATION_FILE = Path("kubernetes/kustomization.yaml")

IMAGES = [
    "748241639517.dkr.ecr.us-east-1.amazonaws.com/expense-tracker-dev-backend",
    "748241639517.dkr.ecr.us-east-1.amazonaws.com/expense-tracker-dev-frontend",
]


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 scripts/update-kustomize-images.py <release-version>")

    version = sys.argv[1]

    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        sys.exit(f"Invalid release version: {version}")

    if not KUSTOMIZATION_FILE.is_file():
        sys.exit(f"File not found: {KUSTOMIZATION_FILE}")

    content = KUSTOMIZATION_FILE.read_text()

    updated_content = content

    for image in IMAGES:
        pattern = re.compile(
            r"(- name: " + re.escape(image) + r"\n\s+newTag: )\"?[^\"\n]+\"?"
        )

        updated_content, count = pattern.subn(
            lambda match: match.group(1) + f'"{version}"',
            updated_content,
        )

        if count != 1:
            sys.exit(
                f"Expected exactly one entry for {image}, found {count}. "
                "No changes written."
            )

    if updated_content == content:
        print(f"Both image tags are already set to {version}.")
        return

    KUSTOMIZATION_FILE.write_text(updated_content)

    print(f"Updated backend and frontend image tags to {version}.")


if __name__ == "__main__":
    main()

