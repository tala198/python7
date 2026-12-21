#!/usr/bin/python3

import sys

if len(sys.argv) == 2:
    word = sys.argv[1]
    count = 0

    for letter in word:
        if letter == "z":
            print("z", end="")
            count += 1

    if count == 0:
        print("none")
    else:
        print()
else:
    print("none")
