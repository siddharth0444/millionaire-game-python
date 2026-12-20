# 🧠 Python Quiz Game (KBC-Style)

[![Tests](https://github.com/siddharth0444/millionaire-game-python/actions/workflows/tests.yml/badge.svg)](https://github.com/siddharth0444/millionaire-game-python/actions/workflows/tests.yml)

A command-line quiz game inspired by Kaun Banega Crorepati, made to practise Python fundamentals.

## 📋 How the game works

1. There are 11 questions with four options each, worth from ₹1,00,000 to ₹60,00,000.
2. Answer with `a`, `b`, `c` or `d` (or `1` to `4`). Typos are asked again.
3. A wrong answer ends the game, and you leave with your last safe prize.
4. ₹4,50,000 and ₹30,00,000 are safe: once you win them, you can't drop below them.
5. Type `50` once per game to remove two wrong options.
6. Type `q` to stop and keep everything you have won so far.

## ▶️ How to run

You need Python 3.10 or newer. There is nothing to install.

```bash
git clone https://github.com/siddharth0444/millionaire-game-python.git
cd millionaire-game-python
python main.py
```

## ➕ Add your own questions

Add the question to `QUESTIONS` in `questions.py`, and a prize for it to `PRIZES`. The tests check that every question has four different options, a valid answer and a prize.

## 🧪 Tests

```bash
pip install pytest
pytest
```
