# Wordle solver

A small helper for [Wordle](https://www.nytimes.com/games/wordle/index.html), written in January 2022. You tell it each guess and the colours you got back. It narrows down the words that could still be the answer and suggests the 7 best guesses to try next.

<img src="cmd.png" alt="The solver running in a terminal, suggesting guesses" height="400" width="400"/><img src="eg.png" alt="The matching Wordle game" height="400" width="400"/>

## How it picks a guess

1. **Keep only the words that fit what you know.** A word is ruled out if it:
   - uses a grey letter
   - doesn't have a green letter in its known position
   - has a yellow letter in the same spot it was yellow before
   - is missing any yellow letter
2. **Score each remaining word by how common its letters are.** Count how often each letter appears across the words that are still possible. A word's score is the total for its distinct letters, leaving out letters already known to be green. Common letters split the remaining words most evenly, so a guess that uses many of them rules out the most words. Each letter counts only once per word, so the solver prefers five different letters to repeats.
3. **Suggest the top 7.**

With the full word list, the first suggestion is **SERAI**.

## How well it does

[`simulate.py`](simulate.py) plays the solver against every one of the 9,972 words in `words.txt`. In each game it always plays its top suggestion, and the colours come from Wordle's real rules for repeated letters.

| | |
| --- | --- |
| Average guesses, when solved | **4.32** |
| Solved within 6 guesses | **93.4%** |
| Solved at all | 97.5% (9,722 of 9,972) |

| Guesses | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Words | 1 | 169 | 1,961 | 3,995 | 2,359 | 830 | 271 | 94 | 42 |

The 250 words it never solves come from one bug, involving repeated letters. If a guess has two copies of a letter and the answer has only one, Wordle colours the extra copy grey. The solver then rules that letter out entirely, which throws the real answer away. 213 of the 250 failures are words that themselves repeat a letter, like *aback* or *abase*.

The list itself is also harder than the real game. `words.txt` has every five-letter word in NLTK's English word list, including obscure ones like *aalii*. Wordle's own answers are common words, so it should do better on those.

## Using it

```sh
python auto.py
```

After each suggestion, type the word you played, then the colours you got: `g` for green, `y` for yellow and `b` for grey (for example `bgybb`). Stop when you get `ggggg`. Some suggestions may not be in Wordle's dictionary. If Wordle rejects one, play the next suggestion instead.

| File | What it is |
| --- | --- |
| `auto.py` | The interactive solver |
| `manual.py` | An earlier version, with the clues typed into the code |
| `simulate.py` | Plays every word and reports the numbers above |
| `getting all the words.py` | Builds `words.txt` from NLTK's word list |
