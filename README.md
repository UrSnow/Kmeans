# Assignment 2: K-Means Clustering

This project contains a simple NumPy implementation of the K-means clustering
algorithm for the Assignment 2 dataset.

## File

- `Assignment_2.py` - runs K-means with `k = 3` on the hard-coded 2D dataset.

## What The Program Does

The program:

1. Stores the assignment dataset as a NumPy array.
2. Reads 6 numbers from standard input.
3. Uses those 6 numbers as the initial coordinates for 3 cluster centres:
   - values 1 and 2: first centre
   - values 3 and 4: second centre
   - values 5 and 6: third centre
4. Repeatedly assigns points to the nearest centre and updates each centre.
5. Stops when the centres no longer change.
6. Prints the final sum of squared errors, rounded to 4 decimal places.

## Requirements

Only NumPy is required.

```bash
pip install numpy
```

## How To Run

Run the script and enter the 6 initial centroid values, one per line:

```bash
python Assignment_2.py
```

Example input:

```text
0.45
0.55
0.70
0.71
0.11
0.67
```

Expected output:

```text
1.1053
```

Another sample input:

```text
0.85
0.14
0.32
0.76
0.21
0.36
```

Expected output:

```text
0.4379
```

## Notes

The script is designed for the assignment autograder, so it prints only the
final numeric result and no extra labels or messages.
