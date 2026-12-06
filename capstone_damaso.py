"""
ISM2411 Capstone — Small-Business Loan Portfolio Analysis
Author: Damaso Rodriguez
Date:   12/6/26

Business Questions:
  1. TBD
  2. TBD
  3. TBD

AI Disclosure: ClaudeAI helped me with general instructions, like folder/file creation and file links.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Make sure the charts folder exists so savefig never crashes on a fresh download
os.makedirs("charts", exist_ok=True)

# 1. LOAD 
DATA_FILE = "data/capstone_finance.csv"
df = pd.read_csv(DATA_FILE)
print("Raw shape:", df.shape)
print(df.head())
df.info()
print(df.isnull().sum())
print(df.describe())

#  DATA QUALITY ISSUES OBSERVED (M13)
# - Some columns have missing values (e.g., 'credit_score', 'annual_income').
# - Application Date is missing in 30 rows.
# - Credit score and Region is missing in some rows.
# - There are duplicate rows in the dataset.
# - Loan amount and Profit are text.