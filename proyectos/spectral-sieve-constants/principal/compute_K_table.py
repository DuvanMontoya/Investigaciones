# compute_K_table.py
import mpmath as mp
from math import prod
import hashlib, json, csv

mp.mp.dps = 80  # precision

# Euler constant and zeta(2)
gamma = mp.euler
zeta2 = mp.pi**2/6

# Put here the list of discriminants you tested and their invariants (D, h, w)
# Example for canonical set (adjust/extend to your 11)
# For imaginary quadratics fundamental discriminant D>0 (we use absolute D)
data = [
    {"D":3, "h":1, "w":6},
    {"D":4, "h":1, "w":4},
    {"D":7, "h":1, "w":2},
    {"D":11,"h":1, "w":2},
    {"D":19,"h":1, "w":2},
    {"D":43,"h":1, "w":2},
    {"D":67,"h":1, "w":2},
    {"D":163,"h":1,"w":2},
    # add the remaining 3 you used up to 11...
]

def prod_over_prime_dividing_D(D):
    # compute product_{p|D} (1 - 1/p)^{-1}
    import sympy as sp
    pf = sp.factorint(D)
    p_list = list(pf.keys())
    val = mp.mpf('1')
    for p in p_list:
        val *= (1 - 1/mp.mpf(p))**(-1)
    return val

results = []
for entry in data:
    D = entry["D"]
    h = mp.mpf(entry["h"])
    w = mp.mpf(entry["w"])
    # L(1,chi) from class number formula for imaginary quadratics:
    # L(1,chi) = (2*pi*h)/(w*sqrt(D))
    L1 = (2*mp.pi * h) / (w * mp.sqrt(D))
    C_arch = (2*mp.pi * mp.e**(-gamma)) / (mp.sqrt(D) * w)
    local = prod_over_prime_dividing_D(D)
    K = C_arch * mp.sqrt(L1 / zeta2) * local
    results.append({"D":D, "h":int(h), "w":int(w), "C_arch":mp.nstr(C_arch,50),
                    "L1":mp.nstr(L1,50), "K":mp.nstr(K,60), "local":mp.nstr(local,40)})

# Output CSV
with open("K_table.csv","w",newline='') as f:
    writer = csv.DictWriter(f, fieldnames=["D","h","w","C_arch","L1","local","K"])
    writer.writeheader()
    for r in results:
        writer.writerow(r)

# Print results and generate checksum
out_text = json.dumps(results, indent=2)
print(out_text)

# checksum
h = hashlib.sha256(out_text.encode()).hexdigest()
print("SHA256:", h)