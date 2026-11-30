# Week 7 Lab: Inventory Desk

This program manages product inventory using a `Product` class and a dictionary keyed by product code (`ID01`, `ID02`).

## Test and Change Note
- **Test:** I tested entering invalid inputs such as letters (`"abc"`) and negative numbers (`"-5"`) when asked for the sell quantity.
- **Change:** At first `int()` caused a `ValueError` error on non-numeric inputs, so I added a `.isdigit()` check before converting the input to an integer.