"""Store my pillow's one-line complaint as entry.txt.

The cold side of the pillow has feelings too, and this script is
in charge of writing its grievance down.
"""

import os

ENTRY = "You flip me to the cold side at 3 a.m. like I betrayed you, when you're the one who brought the heat and the worries."


def output_directory():
    # The harness mounts /output; fall back to a local folder otherwise.
    if os.path.isdir("/output"):
        return "/output"
    here = os.path.join(os.getcwd(), "output")
    os.makedirs(here, exist_ok=True)
    return here


def main():
    destination = os.path.join(output_directory(), "entry.txt")
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print("done ->", destination)


if __name__ == "__main__":
    main()
