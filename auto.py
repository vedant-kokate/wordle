from collections import Counter, defaultdict

SUGGESTIONS = 7


def load_words():
    """Every five-letter word from NLTK, plus Wordle's own answer list (NLTK misses words like 'began')."""
    words = set(open("words.txt").readline().split())
    words |= set(open("answers.txt").read().split())
    return sorted(words)


def freq(words):
    fr = defaultdict(int)
    for w in words:
        for ch in w:
            fr[ch] += 1
    return fr


def getscore(w, fr, g):
    # Each distinct letter counts once; letters already known to be green add nothing new.
    return sum(fr[l] for l in set(w) if l not in g)


def best_words(words, g, n=SUGGESTIONS):
    fr = freq(words)
    return sorted(words, key=lambda w: (getscore(w, fr, g), w), reverse=True)[:n]


def feedback(guess, answer):
    """The colours Wordle shows for `guess` if the answer is `answer` (g/y/b), repeated letters included."""
    result = ["b"] * 5
    left = Counter(a for a, b in zip(answer, guess) if a != b)
    for i, (gch, ach) in enumerate(zip(guess, answer)):
        if gch == ach:
            result[i] = "g"
        elif left[gch] > 0:
            result[i] = "y"
            left[gch] -= 1
    return "".join(result)


def filter_words(words, guess, result):
    # A word is still possible only if it would have produced exactly these colours.
    return [w for w in words if feedback(guess, w) == result]


def main():
    words = load_words()
    g = [""] * 5
    while True:
        print("Total possible words =", len(words))
        print("Best guesses -", *best_words(words, g), sep=",")
        print("your guess?")
        guess = input().strip().lower()
        print("result?")
        s = input().strip().lower()
        if s == "ggggg":
            break
        for i in range(5):
            if s[i] == "g":
                g[i] = guess[i]
        words = filter_words(words, guess, s)


if __name__ == "__main__":
    main()
