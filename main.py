# The Office One-Liner Open
# One short office-life joke in a single line.
# The twist is on the meeting that exists to discuss too many meetings.
# Nobody in the room noticed the irony, which is the whole point of the joke.
import os

JOKE = "We scheduled a meeting to discuss why we have too many meetings, and it ran over by an hour."
MAX_CHARS = 280

def check_joke():
    line = JOKE.strip()
    if not line:
        raise ValueError("joke must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"joke is {len(line)} chars, over the {MAX_CHARS} limit")
    return line

def publish_joke():
    line = check_joke()
    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(line + "\n")

if __name__ == "__main__":
    publish_joke()
