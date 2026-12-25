import os

EXCUSE = (
    "Sorry I'm late; the office printer printed my timesheet "
    "as a hostage note and I negotiated with tray two."
)


def write_excuse():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    write_excuse()
