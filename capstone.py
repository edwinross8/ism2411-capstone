# Capstone Project Module 16
# ISM2411 Business Data Analysis Capstone
#
# Author: Edwin Ross
# Date: 2024-06-05

import pandas as pd
import matplotlib.pyplot as plt

# 1. LOAD DATA

df = pd.read_csv("data/retail_sales.csv")

print("Original Dataset")
print(df.head())

print("\nDataset Information")
print(df.info())

print("\nMissing Values")
print(df.isnull().sum())

print("\nDataset Shape")
print(df.shape)