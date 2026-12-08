"""One Packet, One Genius Upgrade: pangrattato-style toasted noodle crumbs."""

import os

ENTRY = (
    "Crush a quarter of the dry block, toast it in oil 90 seconds until amber, "
    "crackling and nutty-scented, then shower crumbs over the steaming bowl so silky meets shattering crunch."
)

def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry must be 1-180 characters (gate limit), got {len(text)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(text)

if __name__ == "__main__":
    main()
