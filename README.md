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

## A case worth testing

What should happen if an exam average looks like a pass only after rounding? Scores of 70, 70 and 69.99 give an average just below 70. The [exam script](day_2/practice/exam_scores.py) displays 70.0 but correctly prints `Fail` because it compares the original average with the pass mark.

The [tests](tests/test_exercises.py) run each script with sample inputs. They include that borderline result, an exact pass, a zero radius and a checkout with multiple items and one delivery fee.
