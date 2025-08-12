import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns 
import numpy as np 

file_path = r"C:/Users/HP1/Desktop/Restaurant Data.csv.xlsx"

if os.path.exists(file_path):
    print("✅ yes my dear.")
    df = pd.read_excel(file_path)
    print(df.head())
    df.drop(columns=['transaction_type'],inplace=True)
    print(df)
else:
    print("❌ Nothing :)")
    print(f"path is, {os.path.abspath(file_path)}")

corr_mate=df.corr(numeric_only=True)
print(corr_mate)
plt.figure(figsize=(10,8))
sns.heatmap(corr_mate,annot=True,cmap='coolwarm',fmt=".2f")
plt.title("Corrlation of Restaurent Data")
plt.show()
