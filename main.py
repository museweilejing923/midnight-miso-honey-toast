"""Midnight Miso-Honey Butter Toast: salted-caramel umami on one slice."""
import os, sys
ENTRY = ("Midnight Miso-Honey Butter Toast. Start with 1 thick slice of white bread. "
    "Toast it in a dry pan 1 minute per side until deep gold with crisp edges. "
    "While it toasts, mash 1 tbsp soft butter, 1 tsp white miso and 2 tsp honey into a glossy paste. "
    "Spread it thick over the hot toast so it melts into every pore, then shower with 1 tsp sesame seeds toasted 20 seconds in the same pan. "
    "Rest 20 seconds. First bite: shattering crust, molten salty-sweet butter, a warm umami hum like salted caramel. "
    "No oven, no fuss, ready in 3 minutes.")
MAX_LEN = 600
REQUIRED_PARTS = ("1 thick slice", "1 tbsp soft butter", "1 tsp white miso",
    "2 tsp honey", "1 tsp sesame seeds")
EXPECTED = (ENTRY + "\n").encode("utf-8")
def reject(message):
    print(f"rejected: {message}", file=sys.stderr)
    raise SystemExit(1)
def validate_shape(text):
    """Check the recipe's basic shape: present, in range, clean UTF-8."""
    if text.strip() == "": reject("recipe is blank")
    if len(text) > MAX_LEN: reject(f"recipe runs past {MAX_LEN} characters")
    if any(ord(ch) < 32 for ch in text): reject("recipe carries a control character")
    try: text.encode("utf-8")
    except UnicodeEncodeError: reject("recipe is not UTF-8 encodable")
def validate_marks(text):
    """Check every required part is present and the recipe closes cleanly."""
    for part in REQUIRED_PARTS:
        if part not in text: reject(f"recipe must keep {part}")
    if not text.endswith("."): reject("recipe must close with a period")
def check_entry(text):
    """Run the full entry check: shape first, then required parts."""
    validate_shape(text); validate_marks(text)
def emit(path):
    with open(path, "wb") as fh: fh.write(EXPECTED)
def confirm(path):
    with open(path, "rb") as fh:
        if fh.read() != EXPECTED: reject("written bytes differ from entry")
def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    emit(path); confirm(path)
if __name__ == "__main__":
    main()
