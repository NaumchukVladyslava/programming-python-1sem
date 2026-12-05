print("Naumchuk Vladyslava, IT-31")

import math
import random
from datetime import datetime
from pathlib import Path

year = 2009
history = Path(__file__).parent / "results" / "history.csv"
header = "# datetime;score;seconds"


def make_tasks():
    root = random.randint(5, 25)
    n = random.randint(3, 8)
    a, b = random.randint(10, 99), random.randint(10, 99)
    nn = random.randint(5, 10)
    k = random.randint(2, 4)
    percent = random.choice([5, 10, 15, 20, 25])
    base = random.randrange(100, 501, 20)
    return [
        (f"sqrt({root * root})", math.isqrt(root * root)),
        (f"{n}!", math.factorial(n)),
        (f"gcd({a}, {b})", math.gcd(a, b)),
        (f"comb({nn}, {k})", math.comb(nn, k)),
        (f"{percent}% of {base}", base * percent // 100),
    ]


def save_attempt(when, score, seconds):
    history.parent.mkdir(exist_ok=True)
    new = not history.exists()
    with history.open("a", encoding="utf-8") as f:
        if new:
            f.write(header + "\n")
        f.write(f"{when:%Y-%m-%d %H:%M};{score};{seconds:.1f}\n")


def load_history():
    rows = []
    with history.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            dt, score, sec = line.split(";")
            rows.append((dt, int(score), float(sec)))
    return rows


def main():
    random.seed(year)            # однакові приклади при кожному запуску
    tasks = make_tasks()

    score = 0
    start = datetime.now()
    for i, (text, answer) in enumerate(tasks, 1):
        try:
            raw = input(f"{i}) {text} = ")
        except EOFError:
            raw = ""
        try:
            ok = int(raw.strip()) == answer
        except ValueError:
            ok = False
        if ok:
            score += 1
            print("   correct")
        else:
            print(f"   wrong, answer: {answer}")
    end = datetime.now()
    seconds = (end - start).total_seconds()
    print(f"score: {score}/{len(tasks)}, time: {seconds:.1f} s")

    save_attempt(start, score, seconds)
    rows = load_history()
    best = max(rows, key=lambda r: (r[1], -r[2]))
    print(f"attempts: {len(rows)}, best: {best[1]}/{len(tasks)} in {best[2]:.1f} s ({best[0]})")


if __name__ == "__main__":
    main()