# Python Intro

I wrote these 14 short Python scripts to practise working with data types, variables and operators. The examples use fictional data, from a stock watchlist to a shopping basket.

## Try the position sizing exercise

With £500 available to risk and £8 at risk per share, how many whole shares fit within the limit? The [position sizing script](data_types/position_sizing.py) uses floor division to get 62 shares. That puts £496 at risk. One more share would take it to £504.

Run these commands from the repository root with Python 3. No extra packages are needed.

```sh
python3 data_types/position_sizing.py
python3 -m unittest discover -s tests -v
```

## Exercises by topic

| Topic | Scripts |
| --- | --- |
| [Data types](data_types/) | [Collections](data_types/collections_practice.py) · [Position sizing](data_types/position_sizing.py) |
| [Variables and built-ins](variables/) | [Variables and input](variables/variables.py) · [Circle calculations](variables/circle_calculations.py) · [Exam scores](variables/practice/exam_scores.py) · [Weekly profit and loss](variables/practice/pnl_list.py) · [Shopping checkout](variables/practice/shopping_checkout.py) |
| [Operators](operators/) | [Numeric types](operators/numeric_types.py) · [Geometry](operators/geometry.py) · [Lines and quadratics](operators/lines_and_quadratics.py) · [String membership](operators/string_membership.py) · [Conversions and parity](operators/conversions_and_parity.py) · [Division and equality](operators/division_and_equality.py) · [Earnings, time and powers](operators/earnings_time_and_powers.py) |

## What the tests check

The [tests](tests/test_exercises.py) run each script and check its console output. One case checks whether rounding can turn a failing score into a pass. Scores of 70, 70 and 69.99 give an average just below 70. The [exam script](variables/practice/exam_scores.py) displays 70.0 and prints `Fail` because it compares the unrounded average with the pass mark.

Some exercises come from [Asabeneh Yetayeh’s 30 Days of Python](https://github.com/Asabeneh/30-Days-Of-Python). I added my own practice problems and tests.
