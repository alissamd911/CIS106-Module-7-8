#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Jun 12 14:00:12 2026

@author: alissadinsmore
"""

# Get inputs from the user
start = float(input("Enter the start value: "))
stop = float(input("Enter the stop value: "))
increment = float(input("Enter the increment value: "))

current = start

# Loop from start to stop value
while current <= stop:
    print(current)
    current += increment