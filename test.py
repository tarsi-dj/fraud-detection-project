import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Charger le dataset
df = pd.read_csv("credit_card_transactions.csv")

# Séparer fraudes et normales
fraud = df[df["is_fraud"] == 1]
normal = df[df["is_fraud"] == 0]

# Histogramme avec échelle log pour mieux voir les fraudes
plt.figure(figsize=(10,5))
plt.hist(normal["amt"], bins=np.logspace(0, np.log10(df["amt"].max()), 50), alpha=0.7, label="Normal")
plt.hist(fraud["amt"], bins=np.logspace(0, np.log10(df["amt"].max()), 50), alpha=0.7, label="Fraude", color='red')
plt.xscale('log')  # échelle logarithmique
plt.title("Distribution des montants : normal vs fraude (échelle log)")
plt.xlabel("Montant (log scale)")
plt.ylabel("Nombre de transactions")
plt.legend()
plt.show()