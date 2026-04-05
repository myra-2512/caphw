import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

penguin = pd.read_csv('Penguins Data.csv')
print(penguin.head())

print(penguin.isnull().sum())

sns.pairplot(penguin.dropna(), hue='Species', palette='viridis')
plt.show()

sns.boxplot(x='Species', y='Culmen Length (mm)', data=penguin)
plt.title('Boxplot of Culmen Length by Species')    
plt.show()

sns.countplot(x='Gender', data=penguin, palette='viridis')
plt.title('Count of Penguins by Gender')
plt.show()

