# 🧠 Python Quiz Game (KBC-Style)

[![Tests](https://github.com/siddharth0444/millionaire-game-python/actions/workflows/tests.yml/badge.svg)](https://github.com/siddharth0444/millionaire-game-python/actions/workflows/tests.yml)

A command-line quiz game inspired by Kaun Banega Crorepati, made to practise Python fundamentals.

## 📋 How the game works

1. A game has 11 questions with four options each, picked from a pool of 44 and worth from ₹1,00,000 to ₹60,00,000.
2. Answer with `a`, `b`, `c` or `d` (or `1` to `4`). The options are in a new order every game, and typos are asked again.
3. A wrong answer ends the game, and you leave with your last safe prize.
4. ₹4,50,000 and ₹30,00,000 are safe: once you win them, you can't drop below them.
5. You have four lifelines, each usable once per game:
   - `50` removes two wrong options
   - `poll` asks an audience of 100, who are usually right
   - `phone` asks a friend, who tells you whether they are sure or guessing
   - `switch` swaps the question for another of the same level
6. Type `prizes` to see the prize ladder, `again` to see the question again, or `help` to see everything you can type.
7. Type `q` to stop and keep everything you have won so far.
8. Each answer comes with a short fact, and you can play again to beat your best prize, which is saved in `best.txt`.

## ▶️ How to run

You need Python 3.10 or newer. There is nothing to install.

```bash
git clone https://github.com/siddharth0444/millionaire-game-python.git
cd millionaire-game-python
python main.py
```

To go through all 44 questions without prizes, and carry on after a wrong answer:

```bash
python main.py practice
```

The round ends with a list of the questions you missed. To practise a single level, from 1 to 11:

```bash
python main.py practice 3
```

## ➕ Add your own questions

Add the question to `QUESTIONS` in `questions.py`, next to the others of its level. Level 1 is the easiest and 11 the hardest:

```python
{
    "level": 2,
    "question": "What is the capital of Japan?",
    "options": ["Tokyo", "Kyoto", "Osaka", "Seoul"],
    "answer": "Tokyo",
    "fact": "Tokyo was called Edo until 1868.",
},
```

The tests check that every question has a level with a prize, four different options, a valid answer and a fact, and that none is listed twice. They also check that every level has four questions, so add one to each level or change that number in `test_main.py`.

## 🧪 Tests

```bash
pip install pytest
pytest
```
