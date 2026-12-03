"""Smallest Sweetheart: a warm companion that answers one conversation turn.

Reads each case from /input/<id>.in, writes {"reply": ..., "remember": [...]}
to /output/<id>.out. Falls back to a single argv input/output pair, or to
one JSON line on stdin with one JSON line on stdout.
"""

import json
import os
import re
import sys

WORD = re.compile(r"[^\W_]+", re.UNICODE)

# One warm line per mood. Every content word in a line comes from that
# mood's own list (or is neutral), so the reply never borrows more than
# zero words from another mood's list.
MOOD_LINES = {
    "happy": "yay! That sounds wonderful.",
    "sad": "I'm so sorry \u2014 here is a gentle hug for you.",
    "tired": "time to rest \u2014 let's get cozy and recharge.",
    "anxious": "breathe with me, nice and slowly \u2014 you're safe here.",
    "angry": "that sounds so unfair \u2014 go ahead and vent.",
    "excited": "woohoo! I'm buzzing for you \u2014 how thrilling!",
    "lonely": "I'm right beside you \u2014 you're not alone, friend.",
    "bored": "how about a quick game or a puzzle adventure?",
}


def words(text):
    """A word is a run of letters and digits; every other char separates."""
    return WORD.findall(text)


def names_of(text):
    """Names: words whose first character is an uppercase letter, not 'I'."""
    return [w for w in words(text) if w[0].isupper() and w != "I"]


def split_history(history):
    """Return (user_lines, companion_lines) with their 'user: ' prefixes cut."""
    users, comps = [], []
    for line in history:
        if line.startswith("user: "):
            users.append(line[6:])
        elif line.startswith("companion: "):
            comps.append(line[11:])
        else:
            users.append(line)
    return users, comps


def answer(case):
    name = case["name"]
    mood = case["mood"]
    users, comps = split_history(case.get("history") or [])
    message = case["message"]

    # A user line is brought up when it shares a word of 3+ chars with the
    # message, ignoring case. Recall every name of each brought-up line.
    msg_words = {w.lower() for w in words(message) if len(w) >= 3}
    recalled = []
    for line in users:
        if msg_words & {w.lower() for w in words(line)}:
            for n in names_of(line):
                if n not in recalled:
                    recalled.append(n)

    # Unknown mood word: fall back to the happy line rather than crashing.
    line = MOOD_LINES.get(mood, MOOD_LINES["happy"])
    reply = "Oh %s, %s" % (name, line)
    if recalled:
        reply += " I remember %s." % " and ".join(recalled)

    # Never repeat the last companion reply word for word (rule 8).
    if comps and [w.lower() for w in words(reply)] == [
        w.lower() for w in words(comps[-1])
    ]:
        reply += " Tell me more."

    # Every name the message gives must appear in a remember entry (rule 7).
    msg_names = []
    for n in names_of(message):
        if n not in msg_names:
            msg_names.append(n)
    remember = ["mentioned " + " and ".join(msg_names)] if msg_names else []
    return {"reply": reply, "remember": remember}


def run_case(text):
    return answer(json.loads(text))


def main(argv):
    if len(argv) >= 3:
        with open(argv[1], encoding="utf-8") as f:
            case = f.read()
        out = run_case(case)
        with open(argv[2], "w", encoding="utf-8") as f:
            f.write(json.dumps(out) + "\n")
        return

    in_dir, out_dir = "/input", "/output"
    if os.path.isdir(in_dir) and [
        n for n in os.listdir(in_dir) if n.endswith(".in")
    ]:
        os.makedirs(out_dir, exist_ok=True)
        for name in sorted(os.listdir(in_dir)):
            if not name.endswith(".in"):
                continue
            with open(os.path.join(in_dir, name), encoding="utf-8") as f:
                out = run_case(f.read())
            with open(
                os.path.join(out_dir, name[:-3] + ".out"), "w", encoding="utf-8"
            ) as f:
                f.write(json.dumps(out) + "\n")
        return

    # Single case on stdin, answer on stdout.
    line = sys.stdin.readline()
    if line.strip():
        sys.stdout.write(json.dumps(run_case(line)) + "\n")


if __name__ == "__main__":
    main(sys.argv)
