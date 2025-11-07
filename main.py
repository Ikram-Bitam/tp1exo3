def extended_gcd(a, b):
    if b == 0:
        return (a, 1, 0)
    else:
        g, x1, y1 = extended_gcd(b, a % b)
        x = y1
        y = x1 - (a // b) * y1
        return (g, x, y)

def mod_inverse(a, n):
    g, x, y = extended_gcd(a, n)
    if g != 1:
        return None
    else:
        return x % n

def units(n):
    U = []
    for a in range(1, n):
        g, _, _ = extended_gcd(a, n)
        if g == 1:
            U.append(a)
    return U

def order_mod(a, n):
    g, _, _ = extended_gcd(a, n)
    if g != 1:
        return None
    k = 1
    valeur = a % n
    while valeur != 1:
        valeur = (valeur * a) % n
        k += 1
    return k

def is_cyclic(n):
    U = units(n)
    taille = len(U)
    generateurs = []
    for a in U:
        if order_mod(a, n) == taille:
            generateurs.append(a)
    if len(generateurs) > 0:
        return True, generateurs
    else:
        return False, []

for n in [11, 14, 16]:
    print(f"\nRésultats pour n = {n}")
    U = units(n)
    print(f"Éléments inversibles (unités) : {U}")
    print(f"Nombre d'unités = {len(U)}")
    print("Inverses modulaires :")
    for a in U:
        inv = mod_inverse(a, n)
        print(f"  {a}⁻¹ ≡ {inv} (mod {n})")
    cyclique, generateurs = is_cyclic(n)
    if cyclique:
        print("Le groupe est cyclique.")
        print(f"Générateurs possibles : {generateurs}")
    else:
        print("Le groupe n'est pas cyclique.")
