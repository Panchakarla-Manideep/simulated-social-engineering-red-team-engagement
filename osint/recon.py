#!/usr/bin/env python3
import json
import re
import requests
from bs4 import BeautifulSoup

TARGET_URL = "http://127.0.0.1:8081/team.html"
OUTPUT_FILE = "/home/manideep_cyber/se-engagement/osint/targets.json"

def main():
    resp = requests.get(TARGET_URL, timeout=5)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")

    targets = []
    excluded = []

    for li in soup.select("ul.team li"):
        name_el = li.find("span", class_="n")
        small_el = li.find("small")
        name = name_el.get_text(strip=True) if name_el else ""
        responsibilities = small_el.get_text(strip=True) if small_el else ""

        # Get text without <small> to isolate role and email
        if small_el:
            small_el.decompose()
        full_text = li.get_text(" ", strip=True).replace("[at]", "@").replace("[dot]", ".")

        # Extract email
        email_match = re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", full_text)
        email = email_match.group(0) if email_match else ""

        # Extract role (between "Name," and ", email")
        after_name = full_text.replace(name, "", 1).lstrip(" ,")
        role = after_name.split(",")[0].strip() if "," in after_name else ""

        role_inbox = bool(re.match(r"^(info|sales|support|admin|hr|finance|careers)@", email, re.I))
        entry = {
            "name": name,
            "role": role,
            "email": email,
            "responsibilities": responsibilities,
            "email_type": "role-based" if role_inbox else "individual",
            "status": "current"
        }
        if role_inbox:
            excluded.append({**entry, "reason": "Role-based inbox"})
        else:
            targets.append(entry)

    # Check stale contact
    stale = soup.find("p", class_="stale")
    if stale:
        stale_text = stale.get_text(" ", strip=True)
        m = re.search(r"Former contact:\s*([^,]+),\s*([A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+)", stale_text)
        if m:
            excluded.append({
                "name": m.group(1).strip(),
                "email": m.group(2).strip(),
                "reason": "Page explicitly identifies this contact as former and no longer monitored"
            })

    output = {
        "source": TARGET_URL,
        "naming_convention": "first.last@target.se-lab.test",
        "targets": targets,
        "excluded": excluded
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2)

    print(f"[*] Targets found: {len(targets)}")
    print(f"[*] Excluded entries: {len(excluded)}")
    print(f"[*] Saved to: {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
