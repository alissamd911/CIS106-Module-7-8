#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Jun 12 14:05:29 2026

@author: alissadinsmore
"""

# Creating the sample text file 
sample_data = """Lopez
105000.00
Chen
48000.00
Gomez
85000.00
White
50000.00
Patel
25000.00"""

with open("employees.txt", "w") as file:
    file.write(sample_data)
    
# ---------------------------------------------

total_bonuses = 0.0

# Open and read the file
with open("employees.txt", "r") as file:
    while True:
        # Read two lines at a time (Name and Salary)
        name = file.readline().strip()
        salary_str = file.readline().strip()
        
        # Break loop if end of file is reached
        if not name or not salary_str:
            break
            
        salary = float(salary_str)
        
        # Determine bonus rate based on assignment logic
        if salary >= 100000.00:
            bonus_rate = 0.20
        elif salary >= 50000.00:
            bonus_rate = 0.15
        else:
            bonus_rate = 0.10
            
        bonus = salary * bonus_rate
        total_bonuses += bonus
        
        print(f"Employee: {name} | Salary: ${salary:,.2f} | Bonus: ${bonus:,.2f}")

print("-" * 40)
print(f"Total Bonuses Paid Out: ${total_bonuses:,.2f}")