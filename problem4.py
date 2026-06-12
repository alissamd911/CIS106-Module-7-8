#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Jun 12 14:08:13 2026

@author: alissadinsmore
"""

# Creating the sample text file
sample_inventory = """Laptop
3
850
Mouse
15
20
Monitor
4
150
Keyboard
6
45
DeskChair
2
120"""

with open("inventory.txt", "w") as file:
    file.write(sample_inventory)
    
# ---------------------------------------------

total_extended_price = 0.0
order_count = 0

with open("inventory.txt", "r") as file:
    while True:
        # Read three lines at a time
        item = file.readline().strip()
        qty_str = file.readline().strip()
        price_str = file.readline().strip()
        
        if not item or not qty_str or not price_str:
            break
            
        quantity = int(qty_str)
        price = float(price_str)
        
        extended_price = quantity * price
        total_extended_price += extended_price
        order_count += 1
        
        print(f"Item: {item:<8} | Qty: {quantity:<3} | Price: ${price:<6.2f} | Extended Price: ${extended_price:,.2f}")

# Calculate average order if count is greater than zero
average_order = total_extended_price / order_count if order_count > 0 else 0.0

print("-" * 60)
print(f"Sum of All Extended Prices: ${total_extended_price:,.2f}")
print(f"Total Number of Orders:     {order_count}")
print(f"Average Order Value:        ${average_order:,.2f}")