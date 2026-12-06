# Wordle solver

A small helper for [Wordle](https://www.nytimes.com/games/wordle/index.html), written in January 2022. You tell it each guess and the colours you got back. It narrows down the words that could still be the answer and suggests the 7 best guesses to try next.

<img src="cmd.png" alt="The solver running in a terminal, suggesting guesses" height="400" width="400"/><img src="eg.png" alt="The matching Wordle game" height="400" width="400"/>

## How it picks a guess

1. **Keep only the words that fit every clue so far.** A word stays possible only if, played against it, your guess would have shown exactly the colours you got. That handles repeated letters the way Wordle does: if you guess *speed* and only one `e` lights up, words with a single `e` are kept.
2. **Score each remaining word by how common its letters are.** Count how often each letter appears across the words that are still possible. A word's score is the total for its distinct letters, leaving out letters already known to be green. Common letters split the remaining words most evenly, so a guess that uses many of them rules out the most words. Each letter counts only once per word, so the solver prefers five different letters to repeats.
3. **Suggest the top 7.**

It guesses from about 10,000 words: every five-letter word in NLTK's English word list (`words.txt`), plus Wordle's own 2,315 answers (`answers.txt`). The answers are needed because NLTK leaves out words like *began*. With the full list, the first suggestion is **OREAS**.

## How well it does

[`simulate.py`](simulate.py) plays the solver in `auto.py` against every one of Wordle's 2,315 answers. In each game it always plays its top suggestion, and the colours follow Wordle's rules, including repeated letters.

| | |
| --- | --- |
| Solved | **100%** (2,315 of 2,315) |
| Solved within 6 guesses | **93.0%** |
| Average guesses | **4.55** |

| Guesses | 2 | 3 | 4 | 5 | 6 | 7 | 8+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Answers | 30 | 384 | 870 | 600 | 269 | 103 | 59 |

Always taking the first suggestion is harsher than how people actually play. Most of the 10,000 words it guesses from are obscure, and a person picks the most familiar-looking of the 7 suggestions, which is usually the answer sooner.

**A repeated-letter bug, now fixed.** The first version treated any grey letter as absent from the answer. That's wrong when a guess repeats a letter the answer has only once: Wordle colours the extra copy grey, and the solver threw the real answer away. Under the same test, it solved only 93.9% of Wordle's answers. Filtering by the exact colours instead solves all of them.

## Using it

```sh
python auto.py
```

After each suggestion, type the word you played, then the colours you got: `g` for green, `y` for yellow and `b` for grey (for example `bgybb`). Stop when you get `ggggg`. Some suggestions may not be in Wordle's dictionary. If Wordle rejects one, play the next suggestion instead.

| File | What it is |
| --- | --- |
| `auto.py` | The interactive solver; its functions are what `simulate.py` measures |
| `manual.py` | An earlier version, with the clues typed into the code |
| `simulate.py` | Plays every answer and reports the numbers above (`python simulate.py words.txt` plays all of NLTK's words instead) |
| `answers.txt` | Wordle's original 2,315 answers |
| `getting all the words.py` | Builds `words.txt` from NLTK's word list |
