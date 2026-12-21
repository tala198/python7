#!/usr/bin/python3

import sys

if len(sys.argv) ==2:
    answer = input("what was the parameter ? ")
    if sys.argv [1] == answer :
        print ("Good JOB !")
    else :
        print ("NOPE SORRY !")
else :
    print ("none")        