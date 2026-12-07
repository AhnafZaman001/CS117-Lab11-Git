# Storage Estimator - Feature Version

A small Python program from CS-117 Lab 10 that estimates how much storage a collection of files needs and how long it would ideally take to upload.

## Purpose

Given the number of files, the average file size and the upload speed, the program calculates:

- total storage in MB and GB (1 GB = 1024 MB)
- ideal transfer time in seconds and minutes (MB x 8 = megabits, divided by the speed in Mbps)

The transfer time is "ideal": it ignores network overhead, congestion and server limits.

## How to run

Requires Python 3.

```
python storage_estimator.py
```

(On macOS/Linux use `python3 storage_estimator.py`.)

## Example

Input:

```
Enter your name: Ahnaf
Enter number of files: 20
Enter average file size in MB: 50
Enter upload speed in Mbps: 10
```

Output:

```
----- Storage & Transfer Estimate -----
Student: Ahnaf
Total storage (MB): 1000.0
Approx. total storage (GB): 0.98
Ideal transfer time (seconds): 800.0
Ideal transfer time (minutes): 13.33
```

## Author

Muhammad Ahnaf - CMS 590228 - BSCS-16, Section C - CS-117 Introduction to ICT (NUST SEECS)
