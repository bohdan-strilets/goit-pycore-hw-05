# goit-pycore-hw-05

GoIT Python Core — homework 5: closures, generators, functional programming, decorators.

## Task 1 — Caching Fibonacci

[![Task 1](screenshots/01.png)](screenshots/01.png)

_Recursive Fibonacci with a cache stored in a closure._

## Task 2 — Sum of real numbers

[![Task 2](screenshots/02.png)](screenshots/02.png)

_Generator that finds standalone real numbers in text with a regular expression; `sum_profit` adds them up._

## Task 3 — Log analyzer

[![Task 3](screenshots/03.png)](screenshots/03.png)

_CLI script that counts log entries by level and shows details for a chosen level._

```bash
python task_3.py logfile.log          # statistics only
python task_3.py logfile.log error    # statistics + ERROR entries
```

## Task 4 — Assistant bot with error handling

[![Task 4](screenshots/04.png)](screenshots/04.png)

_CLI bot where all input errors (KeyError, ValueError, IndexError) are handled by the `input_error` decorator._
