"""Play the solver against every word in words.txt and report how many guesses it needs.

The scoring and filtering are the same as in auto.py, except that the solver
always plays its top suggestion. Wordle's colours (including repeated letters)
are worked out the way the real game does it.
"""
from collections import Counter, defaultdict

MAX_TURNS = 20  # Wordle allows 6; play on so we can see how far over it goes


def freq(words):
    fr = defaultdict(int)
    for w in words:
        for ch in w:
            fr[ch] += 1
    return fr


def getscore(w, fr, g, y):
    return sum(fr[l] for l in set(w) if l not in g and l not in y)


def best_word(words, g, y):
    fr = freq(words)
    return max(words, key=lambda w: (getscore(w, fr, g, y), w))


def feedback(guess, answer):
    result = ["b"] * 5
    left = Counter(a for a, b in zip(answer, guess) if a != b)
    for i, (gch, ach) in enumerate(zip(guess, answer)):
        if gch == ach:
            result[i] = "g"
        elif left[gch] > 0:
            result[i] = "y"
            left[gch] -= 1
    return "".join(result)


def matches(w, r, g, y):
    for i in range(5):
        if w[i] in r or (g[i] and w[i] != g[i]) or w[i] in y[i]:
            return False
    return all(val in w for v in y.values() for val in v)


def play(answer, words, first_guess):
    r, g, y = set(), [""] * 5, defaultdict(list)
    candidates = list(words)
    for turn in range(1, MAX_TURNS + 1):
        if not candidates:
            return None  # the filter threw the answer away
        guess = first_guess if turn == 1 else best_word(candidates, g, y)
        s = feedback(guess, answer)
        if s == "ggggg":
            return turn
        for i in range(5):
            if s[i] == "b":
                r.add(guess[i])
            elif s[i] == "g":
                g[i] = guess[i]
            else:
                y[i].append(guess[i])
        # Constraints only ever grow, so filtering the current candidates gives
        # the same list as auto.py's filter over all words, just faster.
        candidates = [w for w in candidates if matches(w, r, g, y)]
    return None


if __name__ == "__main__":
    words = sorted(set(open("words.txt").readline().split()))
    first = best_word(words, [""] * 5, defaultdict(list))
    results = [play(a, words, first) for a in words]
    solved = [t for t in results if t is not None]
    print(f"words: {len(words)}")
    print(f"first guess: {first}")
    print(f"solved: {len(solved)} ({len(solved) / len(words):.1%})")
    print(f"average guesses when solved: {sum(solved) / len(solved):.2f}")
    print(f"within 6 guesses: {sum(t <= 6 for t in solved) / len(words):.1%}")
    dist = Counter(solved)
    print("distribution:", {k: dist[k] for k in sorted(dist)})
    print("never solved:", len(words) - len(solved))
