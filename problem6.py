#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Jun 12 14:08:38 2026

@author: alissadinsmore
"""

student_count = 0

# Initial loop control prompt before the loop starts
run_program = input("Do you want to run this program? (Yes/No): ").strip().lower()

# Check if the user entered "yes" or any variation (e.g., "y")
while run_program == "yes" or run_program == "y":
    # Gather inputs inside the loop
    last_name = input("\nEnter student's last name: ").strip()
    score1 = float(input("Enter exam score 1: "))
    score2 = float(input("Enter exam score 2: "))
    
    # Process and display individual results
    average = (score1 + score2) / 2
    print(f"Student: {last_name} | Exam Average: {average:.2f}")
    
    student_count += 1
    
    # Update the loop control variable at the bottom of the loop
    run_program = input("\nDo you want to enter data for another student? (Yes/No): ").strip().lower()

print("-" * 40)
print(f"Program stopped. Total number of students processed: {student_count}")