#!/usr/bin/env python3
import re
import json
import hashlib

with open('targets.json', encoding='utf-8') as f:
    raw = json.load(f)

if isinstance(raw, dict):
    targets = raw.get('targets') or raw.get('personas') or list(raw.values())[0]
else:
    targets = raw

RAW = open('dossier-raw.md', encoding='utf-8').read()
key = {}

def tok(ident):
    t = 'PERSONA_' + hashlib.sha1(ident.lower().encode()).hexdigest()[:8].upper()
    key.setdefault(t, ident)
    return t

red = RAW

# Step 1: Replace emails from targets.json
EMAIL_KEYS = ['email', 'Email', 'email_address', 'mail']
for t in targets:
    email = next((t[k] for k in EMAIL_KEYS if k in t), None)
    if email:
        red = re.sub(re.escape(email), tok(email), red, flags=re.IGNORECASE)

# Step 2: Replace full names, first/last names, and first-initial+last usernames
NAME_KEYS = ['name', 'Name', 'full_name', 'fullname', 'display_name']
for t in targets:
    name = next((t[k] for k in NAME_KEYS if k in t), '').strip()
    if not name:
        continue
    tk = tok(name)
    parts = name.split()
    variants = [name] + parts
    if len(parts) >= 2:
        variants.append(parts[0][0] + parts[-1])
    for s in variants:
        red = re.sub(r'\b' + re.escape(s) + r"('s)?\b", tk, red, flags=re.IGNORECASE)

# Step 3: Catch any leftover email addresses
red = re.sub(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}', lambda m: tok(m.group(0)), red)

with open('dossier-redacted.md', 'w', encoding='utf-8') as f:
    f.write(red)

with open('redaction-key.csv', 'w', encoding='utf-8') as f:
    f.write('token,real_identity\n')
    for t, ident in sorted(key.items()):
        f.write(f'{t},{ident}\n')

print(f'[+] tokenized {len(key)} identities into dossier-redacted.md and redaction-key.csv')
