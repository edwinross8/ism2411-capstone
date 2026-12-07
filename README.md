# Retail Sales Data Analysis

## Video Demonstration

[Watch the Project Walkthrough] (https://www.youtube.com/watch?v=YBvijtGO46A)

# capstone project by Edwin Ross

## Project Overview

This project uses Python, pandas, and Matplotlib to analyze retail sales data, clean up the dataset, calculate revenue, and examine performance based on different factors.

## Dataset

The original dataset contains 5,000 retail sales records with information about:
- Order date
- Product category
- Region
- Unit price
- Quantity sold
- Customer segment

The cleaned dataset is saved in `data/retail_sales_cleaned.csv`.

## Data Cleaning

The data cleaning process included:
- Standardizing column names
- Converting dates and prices into usable formats
- Removing rows with invalid dates
- Removing duplicate records
- Standardizing product category names
- Filling missing regions
- Replacing unusually high quantities and filling missing quantities with the median

## Business Questions

This project examines three main questions:

1. Which product category generates the most revenue, and is that category consistently strongest across regions?

2. Which region generates the least revenue, and the underperformance from lower sales volume or lower average spent per transaction?

3. How does revenue fluctuate throughout the year, which months perform above or below the monthly average, and are there unusual changes worth investigating?

## Project Files

- `capstone.py`: Python script used to clean and analyze the data
- `data/retail_sales.csv`: Original dataset
- `data/retail_sales_cleaned.csv`: Cleaned dataset
- `charts/revenue_by_category_region.png`: Revenue by product category and region
- `charts/revenue_by_region.png`: Revenue by region
- `charts/monthly_revenue.png`: Monthly revenue

## Tools Used

- Python
- pandas
- Matplotlib
- Visual Studio Code
- GitHub
