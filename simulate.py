"""Play the solver in auto.py against a list of answers and report how many guesses it needs.

It always plays the solver's top suggestion, and the colours follow Wordle's
rules (including repeated letters). The solver doesn't know the answer list:
it guesses from all ~10,000 words in load_words().

    python simulate.py                 # Wordle's 2,315 answers
    python simulate.py words.txt       # every word in NLTK's list (much harder)
"""
import sys
from collections import Counter

from auto import best_words, feedback, filter_words, load_words

MAX_TURNS = 20  # Wordle allows 6; play on to see how far over it goes


def play(answer, words, first):
    candidates, g = words, [""] * 5
    for turn in range(1, MAX_TURNS + 1):
        guess = first if turn == 1 else best_words(candidates, g, 1)[0]
        s = feedback(guess, answer)
        if s == "ggggg":
            return turn
        for i in range(5):
            if s[i] == "g":
                g[i] = guess[i]
        candidates = filter_words(candidates, guess, s)
    return None


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "answers.txt"
    answers = sorted(set(open(path).read().split()))
    words = load_words()
    first = best_words(words, [""] * 5, 1)[0]
    results = [play(a, words, first) for a in answers]
    solved = [t for t in results if t is not None]
    print(f"answers: {len(answers)} from {path}, guessing from {len(words)} words")
    print(f"first guess: {first}")
    print(f"average guesses: {sum(solved) / len(solved):.2f}")
    print(f"within 6 guesses: {sum(t <= 6 for t in solved) / len(answers):.1%}")
    print(f"solved at all: {len(solved)} ({len(solved) / len(answers):.1%})")
    dist = Counter(solved)
    print("distribution:", {k: dist[k] for k in sorted(dist)})
