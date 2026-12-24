"""Practice client of the Mobile Apps with Flutter + AI internship, Level 2 Explorer (CareerByteCode). You write Dart and
Flutter; this small Python helper (plain Python 3, nothing to install) writes your set's data files, runs your Dart with the
Dart SDK and checks the output against the right answers. Flutter screens run in DartPad (https://dartpad.dev, free, in the
browser). For the Dart scripts use GitHub Codespaces or install the free Dart SDK (https://dart.dev/get-dart).
Every set (1-20) is its own client: a week of bookings with 3 staff, a live feed of changes and an offline phone copy."""
import json, os, random, re, shutil, subprocess, sys

SHOPS = ["Glow Salon", "Fit Zone Gym", "Smile Dental", "Paws Pet Care", "Zen Yoga", "Quick Fix Mobiles", "Bright Tutors",
         "Spark Car Wash", "Happy Feet Physio", "Green Leaf Spa", "Style Studio", "Clear Eye Clinic", "Rhythm Dance",
         "Shine Laundry", "Book Nook Cafe", "Tech Fix", "Little Stars Daycare", "Ink Tattoo", "Flower Bay", "Cycle World"]
CITIES = ["Chennai", "Madurai", "Bengaluru", "Coimbatore", "Pune", "Hyderabad", "Kochi", "Mumbai", "Delhi", "Jaipur",
          "Lucknow", "Kolkata", "Ahmedabad", "Mysuru", "Trichy", "Chandigarh", "Indore", "Goa", "Vizag", "Puducherry"]
NAMES = ["Asha", "Ravi", "Meena", "Arun", "Divya", "Karthik", "Priya", "Vikram", "Lakshmi", "Suresh", "Nisha", "Gopi"]
STAFF = ["Anu", "Bala", "Chitra"]
DAYS = ["2027-02-01", "2027-02-02", "2027-02-03", "2027-02-04", "2027-02-05", "2027-02-06", "2027-02-07"]
TIMES = [f"{h:02d}:{m:02d}" for h in range(10, 18) for m in (0, 30)]          # 16 slots a day, 10:00 to 17:30
STATES = ["REQUESTED", "CONFIRMED", "CHECKED_IN", "DONE", "CANCELLED", "NO_SHOW"]


def shop(s):
    s = max(1, min(20, int(s)))
    return {"set": s, "biz": SHOPS[s - 1], "city": CITIES[s - 1], "kind": "business that needs a booking app"}


def services(s):
    r = random.Random(7100 + int(s)); base = ["Basic", "Standard", "Premium", "Quick check", "Full session", "Kids"]
    return [{"id": i + 1, "name": n, "mins": r.choice([30, 30, 60]), "price": r.randint(3, 40) * 50} for i, n in enumerate(base)]


def bookings(s):
    """120 bookings over 7 days with 3 staff: id, customer, phone (or null), service, staff, day, time, state, updated
    (seconds). One staff member never has two bookings at the same time."""
    r = random.Random(7300 + int(s)); used = set(); out = []
    while len(out) < 120:
        d, t, st = r.choice(DAYS), r.choice(TIMES), r.choice(STAFF)
        if (d, t, st) in used:
            continue
        used.add((d, t, st))
        out.append({"id": len(out) + 1, "customer": r.choice(NAMES), "phone": None if r.random() < 0.15 else "9" + "".join(str(r.randint(0, 9)) for _ in range(9)),
                    "service": r.randint(1, 6), "staff": st, "day": d, "time": t,
                    "state": r.choices(STATES, [10, 40, 5, 30, 10, 5])[0], "updated": 1000 + len(out) * 10})
    return out


def events(s):
    """The live feed: 40 changes as they arrive (new, cancel, move). Some arrive twice (same id)."""
    r = random.Random(7400 + int(s)); B = bookings(s); out = []
    for i in range(36):
        b = r.choice(B); kind = r.choice(["new", "new", "cancel", "move"])
        out.append({"eid": f"ev{i + 1}", "kind": kind, "booking": b["id"], "amount": price_of(s, b) if kind == "new" else 0})
    out += [dict(out[i]) for i in r.sample(range(36), 4)]
    return out


def local_copy(s):
    """What the phone holds offline: 20 bookings, some changed on the phone (state or time) while offline."""
    r = random.Random(7500 + int(s)); B = [dict(b) for b in bookings(s)[:20]]
    for b in r.sample(B, 6):
        b["time"] = r.choice(TIMES); b["updated"] += 500; b["dirty"] = True
    return B


def server_copy(s):
    """What the server holds now: the same first 20, some changed by staff, plus 5 new bookings."""
    r = random.Random(7600 + int(s)); B = [dict(b) for b in bookings(s)[:25]]
    for b in r.sample(B[:20], 6):
        b["state"] = "CANCELLED" if r.random() < 0.5 else "CONFIRMED"; b["updated"] += r.choice([300, 800])
    return B


def write_data(s):
    os.makedirs("data", exist_ok=True)
    json.dump({"shop": shop(s), "services": services(s), "staff": STAFF, "bookings": bookings(s)}, open("data/app.json", "w", encoding="utf-8"), indent=1)
    json.dump(events(s), open("data/events.json", "w", encoding="utf-8"), indent=1)
    json.dump(local_copy(s), open("data/local.json", "w", encoding="utf-8"), indent=1)
    json.dump(server_copy(s), open("data/server.json", "w", encoding="utf-8"), indent=1)
    return "data/app.json"


def price_of(s, b):
    return 0 if b["state"] in ("CANCELLED", "NO_SHOW") else next(x["price"] for x in services(s) if x["id"] == b["service"])


def dart(file, args=(), timeout=180):
    """Run a Dart file with the Dart SDK and return its output lines. Stops with Dart's own message on an error."""
    exe = shutil.which("dart")
    if not exe:
        sys.exit("No Dart SDK found: open the repo in GitHub Codespaces or install Dart (https://dart.dev/get-dart), then run again.")
    p = subprocess.run([exe, "--disable-analytics", "run", file] + [str(a) for a in args], capture_output=True, text=True, timeout=timeout)
    if p.returncode != 0:
        print(p.stdout.strip()); print(p.stderr.strip())
        sys.exit(f"Dart stopped with an error (exit {p.returncode}). Fix the line it names, then run again.")
    return p.stdout.splitlines()


def flutter_check(path, need):
    """Check a Flutter screen file has what the day asks for (you run it in DartPad). need = {label: regex}."""
    code = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
    got = 0
    for label, rx in need.items():
        ok = re.search(rx, code) is not None; got += ok
        print(f"  {'OK  ' if ok else 'FIX '} {label}")
    return got, len(need)


def kv(lines):
    """key=value lines from your program, as a dict (other lines are printed as they are)."""
    out = {}
    for l in lines:
        if "=" in l and not l.startswith(" "):
            k, v = l.split("=", 1); out[k.strip()] = v.strip()
        else:
            print(l)
    return out


def check(got, want):
    ok = 0
    for k, w in want.items():
        g = got.get(k); good = str(g) == str(w); ok += good
        print(f"  {'OK  ' if good else 'FIX '} {k} = {g}" + ("" if good else f"   (expected {w})"))
    return ok


def ai_replies(s):
    """What a chat AI answered to 6 "move my booking" requests: a suggested staff, day and time each, plus a reason.
    Some suggestions are wrong (taken, outside hours, a staff member who does not exist): your code must check them."""
    r = random.Random(7700 + int(s)); B = bookings(s); taken = {(b["staff"], b["day"], b["time"]) for b in B if b["state"] != "CANCELLED"}
    out = []
    for i in range(6):
        b = B[i * 7]
        d = r.choice(DAYS[2:])
        free = [t for t in TIMES if (b["staff"], d, t) not in taken]
        kind = ["ok", "ok", "taken", "hours", "staff", "ok"][(i + int(s)) % 6]
        if kind == "ok" and free:
            sug = {"staff": b["staff"], "day": d, "time": r.choice(free)}
        elif kind == "taken":
            t = next((t for t in TIMES if (b["staff"], d, t) in taken), None)
            sug = {"staff": b["staff"], "day": d, "time": t or "19:00"}
        elif kind == "hours":
            sug = {"staff": b["staff"], "day": d, "time": "19:30"}
        else:
            sug = {"staff": "Zara", "day": d, "time": "11:00"}
        out.append({"booking": b["id"], "ask": f"{b['customer']} wants to move booking {b['id']} later in the week", "suggest": sug,
                    "reason": "Customer asked for a later day"})
    return out
