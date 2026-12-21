#!/usr/bin/env python3

usr_input = input("What you gotta say?\n")

while True:
    if usr_input == "STOP":
        break
    usr_input = input("I got that! Anything else?: ")
