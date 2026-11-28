# Elimina le guide regione × coltura basate solo sui valori agricoli medi che somigliano più del 30% a un'altra guida.
import glob, re, unicodedata, os, sys
def par(t):
    t = unicodedata.normalize('NFD', t.lower()); t = ''.join(c for c in t if not unicodedata.combining(c)); return re.findall(r'[a-z0-9]+', t)
def sh(t, k=8):
    w = par(t); return {' '.join(w[i:i + k]) for i in range(len(w) - k + 1)}
cart = sys.argv[1]
F = sorted(glob.glob(os.path.join(cart, '*.md')))
S = {f: sh(open(f).read().split('---', 2)[2]) for f in F}
solo_vam = [f for f in F if 'nessuna per zona' in open(f).read()]
tenute = [f for f in F if f not in solo_vam]
tolte = 0
for f in solo_vam:
    if any(len(S[f] & S[g]) / max(1, len(S[f] | S[g])) > 0.3 for g in tenute):
        os.remove(f); tolte += 1
    else:
        tenute.append(f)
print('tolte', tolte, 'tenute', len(tenute))
