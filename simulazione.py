import numpy as np
import math
import random
import matplotlib.pyplot as plt

# impostazione del seed

def set_seed(seed=123):
    random.seed(seed)
    np.random.seed(seed)

# Funzione per la "distanza" tra due distribuzioni di probabilità
def probdd(a, b):
    diff = a - b
    diffp = np.where(diff < 0, 0.0, diff)
    return float(diffp.sum())

# Riffle shuffle
def riffle_shuffle(deck):
    n = len(deck)
    cutv = random.randint(2, n)  # taglio tra 2 e n
    part1_idx = list(range(0, cutv-1))   # lato sinistro
    part2_idx = list(range(cutv-1, n))   # lato destro
    new_idx = []

    for i in range(n):
        if not part1_idx:
            new_idx.extend(part2_idx)
            return deck[new_idx]
        if not part2_idx:
            new_idx.extend(part1_idx)
            return deck[new_idx]
        choose_deck = i % 2
        if choose_deck == 1:
            new_idx.append(part1_idx.pop(0))
        else:
            new_idx.append(part2_idx.pop(0))
    return deck[new_idx]


# ---------- Ranking della permutazione ----------
def perm2rank(p):
    p = np.asarray(p)
    n = p.size
    elems = list(range(1, n+1))
    rank = 0
    for i in range(n-1):
        pos = elems.index(int(p[i]))
        rank += pos * math.factorial(n - 1 - i)
        elems.pop(pos)
    return rank + 1  # 1-based

# ---------- Simulazione veloce ----------
def simulation_fast(deck, R, n_steps, shuffle_fn=riffle_shuffle):
    ld = len(deck)
    M = np.empty((R, n_steps), dtype=np.int32)
    for i in range(R):
        deckv = deck.copy()
        for j in range(n_steps):
            deckv = shuffle_fn(deckv)
            M[i, j] = perm2rank(deckv)
    return M

# ---------- Main esperimento ----------
if __name__ == "__main__":
    set_seed(123)

    deck = np.arange(1, 9, dtype=np.int16)   # Mazzo 1..8
    n_states = math.factorial(len(deck))
    tp = np.full(n_states, 1.0 / n_states, dtype=np.float64)

    R = 1000000   
    n_steps = 9

    # Simulazione con intercalamento alternato
    M = simulation_fast(deck, R, n_steps, shuffle_fn=riffle_shuffle)

    # Frequenze di ogni step
freqs = []
for k in range(n_steps):
    counts = np.bincount(M[:, k], minlength=n_states+1)
    f = counts[1:] / R
    freqs.append(f)

# Distanza dalla distribuzione stazionaria
distanza = np.array([probdd(f, tp) for f in freqs])

# Grafico
x = np.arange(1, n_steps + 1)
plt.plot(x, distanza, marker='o')
plt.title("Distanza dalla distribuzione stazionaria")
plt.xlabel("Numero di Mescolamenti")
plt.ylabel("Distanza")
plt.grid(True, linestyle="--", alpha=0.5)
plt.show()