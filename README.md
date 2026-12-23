# Python practice

Thirty small Python programs for practicing loops, conditions, strings and lists. Each file runs on its own using Python 3 and the standard library.

## Start here

Run a script from the repository folder. On Windows, use `py` if `python` is unavailable.

```sh
python happy_number.py
```

Try `19`. The program squares each digit and adds the results. The sequence reaches 1 in four steps.

```text
19 → 82 → 68 → 100 → 1
```

Try `2` next. This time a number repeats, so the loop stops and reports that the number is unhappy.

## Exercises

| Topic | Programs |
| --- | --- |
| Arithmetic | [Calculator](calculator.py), [operation menu](choose_operation.py), [cubic equation](cubic_equation.py), [range average](range_average.py), [sum of multiples](sum_of_multiples.py) |
| Number properties | [Armstrong numbers](armstrong_number.py), [happy numbers](happy_number.py), [sequences](sequence.py), [combinations and permutations](combinations_permutations.py) |
| Conditions | [Battery level](battery_check.py), [temperature](temperature.py), [triangle check](triangle_check.py), [triangle area](triangle_area.py), [payment](payment.py) |
| Loops | [Loop examples](loops.py), [positive and negative totals](positive_negative_sum.py), [compound interest](compound_interest.py), [seven-segment displays](seven_segment_count.py) |
| Text | [Palindromes](palindrome.py), [character positions](character_positions.py), [unique characters](unique_characters.py), [word lengths](words_checking.py), [string compression](string_compression.py), [Roman numerals](roman_to_number.py) |
| Lists | [List operations](list_append.py), [flatten a list](flatten_list.py), [bubble sort](bubble_sort.py), [square even numbers](square_even_numbers.py), [swapping](swapping.py), [crossover and mutation](list_crossover.py) |

Enter `0` to end the positive and negative totals exercise, `.` to finish entering even-number exercise inputs, and `Quit` or `No` to leave the palindrome loop. The Roman numeral converter accepts standard numerals from I to MMMCMXCIX.

## Check the examples

```sh
python -m unittest discover -s tests -v
```

The tests run the scripts with sample keyboard inputs. They include zero divisors, empty strings, invalid triangles and repeated digits.

The separate [HTML exercise](HTML/index.html) opens directly in a browser.
