# Which finishes first? Finding a repeated number

Problem: does a list of `n` numbers contain any number twice?

| Method | Time | Extra memory | Steps for 1,000 different numbers |
|---|---|---|---|
| Compare every pair | O(n²) | O(1) | 499,500 |
| Sort, then check neighbours | O(n log n) | O(n) for a sorted copy | 9,657 |
| Remember in a set | O(n) on average | O(n) | 1,000 |

## When to use which

- **Every pair:** tiny lists, or when you cannot use extra memory and cannot change the order.
- **Sort:** you also need the data in order, or the values cannot be hashed.
- **Set:** the usual choice when you have memory to spare.

## Interview tip

Say the simple solution first. Then name the cost. Then improve it.

"Comparing every pair is O(n²). With a set it is O(n), but it uses O(n) memory."

## About the step counts

A "step" is one comparison or one set lookup. Steps do not all take the same time.
The list is the worst case: no number repeats, so no method stops early.

## Run it

```bash
python find_repeat.py
```

Try changing `size` in `worst_case_list`. What happens to each count when you double it?
