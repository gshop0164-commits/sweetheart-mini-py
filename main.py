import json, os, re, sys

W = re.compile(r"[^\W_]+")
MOODS = {
 "happy": "yay wonderful delighted celebrate glad sunshine",
 "sad": "sorry hug comfort gentle tissues heart",
 "tired": "rest nap cozy recharge cheer pillow",
 "anxious": "breathe steady safe calm slowly grounded",
 "angry": "vent unfair fuming rant frustrating steam",
 "excited": "thrilling buzzing woohoo eager ecstatic hype",
 "lonely": "company together friend beside alone visit",
 "bored": "game puzzle adventure explore riddle quest",
}

def words(t):
    return W.findall(t)

def names(t):
    return [w for w in words(t) if w[0].isupper() and w != "I"]

def main():
    if len(sys.argv) > 1:
        src = sys.argv[1]
        dst = sys.argv[2] if len(sys.argv) > 2 else None
    else:
        files = sorted(f for f in os.listdir("/input") if f.endswith(".in"))
        src = "/input/" + files[0]
        dst = None
    with open(src, encoding="utf-8") as f:
        case = json.load(f)
    name, mood, hist, msg = case["name"], case["mood"], case["history"], case["message"]
    mwords = {w.lower() for w in words(msg) if len(w) >= 3}
    recalled = []
    last_comp = None
    for line in hist:
        if line.startswith("companion: "):
            last_comp = line[11:]
        elif line.startswith("user: "):
            text = line[6:]
            if mwords & {w.lower() for w in words(text)}:
                for n in names(text):
                    if n not in recalled:
                        recalled.append(n)
    w = MOODS[mood].split()[0]
    if recalled:
        reply = f"{name}, {w} \u2014 thinking of " + " and ".join(recalled) + "."
    else:
        reply = f"{name}, {w} \u2014 here for you."
    if last_comp is not None and [x.lower() for x in words(reply)] == [x.lower() for x in words(last_comp)]:
        reply += " again"
    remember = []
    seen = []
    for n in names(msg):
        if n not in seen:
            seen.append(n)
    while seen:
        entry, seen = "noted " + seen[0], seen[1:]
        while seen and len(entry) + 2 + len(seen[0]) <= 90:
            entry, seen = entry + ", " + seen[0], seen[1:]
        remember.append(entry)
    out = {"reply": reply, "remember": remember[:10]}
    data = json.dumps(out) + "\n"
    if dst:
        with open(dst, "w", encoding="utf-8") as f:
            f.write(data)
    else:
        cid = os.path.basename(src)
        if cid.endswith(".in"):
            cid = cid[:-3]
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + cid + ".out", "w", encoding="utf-8") as f:
            f.write(data)

main()
