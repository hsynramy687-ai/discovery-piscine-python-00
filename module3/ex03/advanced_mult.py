#!/usr/bin/env python3

table = 0
while table <= 10:
    row = ""
    mult = 0
    while mult <= 10:
        val = str(table * mult)
        if mult == 0:
            row = val
        else:
            row = row + " " + val
        mult += 1
    print(f"Table of {table}: {row}")
    table += 1
