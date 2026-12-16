import matplotlib; matplotlib.use("Agg")
import pandas as pd
import json
import math

def load(path):
    df = pd.read_csv(path)
    df.columns = [c.strip().lower() for c in df.columns]
    email_col = next(c for c in df.columns if 'email' in c or c in ('id', 'target'))
    msg_col = next(c for c in df.columns if c in ('message', 'status', 'event', 'result'))
    return df.rename(columns={email_col: 'email', msg_col: 'message'})[['email', 'message']]

def funnel(df):
    total = df[df.message == 'Email Sent']['email'].nunique() or df['email'].nunique()
    def rate(event):
        n = df[df.message == event]['email'].nunique()
        return n, (round(100 * n / total, 1) if total else 0)
    opened, o_pct = rate('Email Opened')
    clicked, c_pct = rate('Clicked Link')
    submitted, s_pct = rate('Submitted Data')
    return {
        'targets': total,
        'opened': opened, 'open_%': o_pct,
        'clicked': clicked, 'click_%': c_pct,
        'submitted': submitted, 'submit_%': s_pct,
        'susceptibility_gap_%': round(c_pct - s_pct, 1)
    }

def ztest(s1, n1, s2, n2):
    if not (n1 and n2):
        return 0.0
    p1, p2 = s1 / n1, s2 / n2
    p_pool = (s1 + s2) / (n1 + n2)
    se = math.sqrt(p_pool * (1 - p_pool) * (1 / n1 + 1 / n2))
    return round((p1 - p2) / se, 2) if se else 0.0

a = load('../campaign/modeled-events-A.csv')
b = load('../campaign/modeled-events-B.csv')
fa, fb = funnel(a), funnel(b)
z = ztest(fa['submitted'], fa['targets'], fb['submitted'], fb['targets'])

out = {
    'A_finance': fa,
    'B_gitlab': fb,
    'ab_test': {
        'z_score': z,
        'significant_at_5_percent': bool(abs(z) >= 1.96),
        'interpretation': 'significant' if abs(z) >= 1.96 else 'not significant'
    }
}

with open('funnel.json', 'w', encoding='utf-8') as f:
    json.dump(out, f, indent=2)

print(open('funnel.json', encoding='utf-8').read())

import matplotlib.pyplot as plt
stages = ['Open %', 'Click %', 'Submit %']
vals_a = [fa['open_%'], fa['click_%'], fa['submit_%']]
vals_b = [fb['open_%'], fb['click_%'], fb['submit_%']]
x = range(len(stages))
w = 0.35
fig, ax = plt.subplots(figsize=(8, 5))
ax.bar([i - w/2 for i in x], vals_a, w, label='Lure A (finance)', color='#2E6F4E')
ax.bar([i + w/2 for i in x], vals_b, w, label='Lure B (gitlab)', color='#1B3B5F')
ax.set_xticks(list(x))
ax.set_xticklabels(stages)
ax.set_ylabel('Rate (%)')
ax.set_title('Conversion Funnel, Lure A vs Lure B')
ax.legend()
for i, v in enumerate(vals_a): ax.text(i - w/2, v + 1, f'{v}%', ha='center', fontsize=9)
for i, v in enumerate(vals_b): ax.text(i + w/2, v + 1, f'{v}%', ha='center', fontsize=9)
plt.tight_layout()
plt.savefig('funnel.png', dpi=120)
print('[+] funnel.png saved')
