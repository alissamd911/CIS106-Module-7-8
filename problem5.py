#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Jun 12 14:08:25 2026

@author: alissadinsmore
"""

# Creating the sample text file 
sample_students = """Garcia
I
15
Martinez
O
12
Adams
I
6
Robinson
O
9
Kim
I
14"""

with open("students.txt", "w") as file:
    file.write(sample_students)
    
# ---------------------------------------------

total_tuition = 0.0
student_count = 0

with open("students.txt", "r") as file:
    while True:
        # Read three lines at a time
        last_name = file.readline().strip()
        district = file.readline().strip()
        credits_str = file.readline().strip()
        
        if not last_name or not district or not credits_str:
            break
            
        credits = int(credits_str)
        
        # Determine tuition rate based on district code
        if district.upper() == 'I':
            cost_per_credit = 250.00
        else:
            cost_per_credit = 500.00
            
        tuition_owed = credits * cost_per_credit
        total_tuition += tuition_owed
        student_count += 1
        
        print(f"Student: {last_name:<8} | Credits: {credits:<3} | Tuition Owed: ${tuition_owed:,.2f}")

print("-" * 50)
print(f"Total Tuition Owed:        ${total_tuition:,.2f}")
print(f"Total Number of Students:  {student_count}")