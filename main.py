# One Line, One Minute: The Vending Machine Pickup Line Contest — entry
# The line speaks as the machine itself: its compressor hum is the
# machine's voice, and the turn is that the hum has been a name all along.
# Writes the single pickup line to entry.txt in the output directory.
import os


def main():
    # One line only: no setup, no title, no second sentence.
    line = "My compressor hums one song all day. It has been your name since Tuesday."
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
