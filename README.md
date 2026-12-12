# 30 Days of Python

I’m learning Python with [Asabeneh Yetayeh’s 30 Days of Python](https://github.com/Asabeneh/30-Days-Of-Python). This repository collects my solutions and the extra problems I use to practise the same ideas. The examples use fictional data.

## Try one exercise

The [position sizing exercise](day_1/day_1_assessment.py) asks how many whole shares fit within a £500 risk limit. Each share risks £8. Buying 62 shares risks £496, while 63 would risk £504. That small difference is why I used floor division.

From the repository root, run these commands with Python 3. No extra packages are needed.

```sh
python3 day_1/day_1_assessment.py
python3 -m unittest discover -s tests -v
```

## Exercise index

| Day | Course exercises | Extra practice |
| --- | --- | --- |
| 1 · Introduction | Practice only | [Collection types](day_1/collections_practice.py) · [Position sizing](day_1/day_1_assessment.py) |
| 2 · Variables and built-ins | [Variables and types](day_2/variables.py) · [Circle calculations](day_2/circle_calculations.py) | [Exam scores](day_2/practice/exam_scores.py) · [Weekly profit and loss](day_2/practice/pnl_list.py) · [Checkout](day_2/practice/shopping_checkout.py) |
| 3 · Operators | [All 23 exercises](day_3) | — |

## Day 3 · Operators

| Exercises | What the script does |
| --- | --- |
| [1–3](day_3/day_3_ex_1-3.py) | Read an age and height, then display integer, float and complex types. |
| [4–7](day_3/day_3_ex_4-7.py) | Calculate areas and perimeters for a triangle, rectangle and circle. |
| [8–11](day_3/day_3_ex_8-11.py) | Compare slopes, find intercepts and distance, and evaluate a quadratic. |
| [12–14](day_3/day_3_ex_12-14.py) | Compare word lengths and check for substrings. |
| [15–17](day_3/day_3_ex_15-17.py) | Combine Boolean expressions, convert types and test whether a number is even. |
| [18–20](day_3/day_3_ex_18-20.py) | Compare floor division, types and integer conversion. |
| [21–23](day_3/day_3_ex_21-23.py) | Calculate weekly earnings and seconds lived, then print a table of powers. |

Run `python3 day_3/day_3_ex_18-20.py` to see a surprising difference. Python accepts `int(2.7)` and returns `2`, but `int("9.8")` raises `ValueError` before the comparison with `10` can run. The script catches that error and prints the reason.

## A case worth testing

What should happen if an exam average looks like a pass only after rounding? Scores of 70, 70 and 69.99 give an average just below 70. The [exam script](day_2/practice/exam_scores.py) displays 70.0 but correctly prints `Fail` because it compares the original average with the pass mark.

The [tests](tests/test_exercises.py) run each script with sample inputs. They include that borderline result, an exact pass, a zero radius and a checkout with multiple items and one delivery fee.
