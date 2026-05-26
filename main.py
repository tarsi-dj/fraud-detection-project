import sqlite3
import pandas as pd

# Charger CSV
df = pd.read_csv("credit_card_transactions.csv")

# Connexion SQLite
conn = sqlite3.connect("fraude.db")

# Envoyer données vers SQL
df.to_sql("transactions", conn, if_exists="replace", index=False)

# Requête SQL
query = """
SELECT 
    cc_num,
    COUNT(*) AS nb_transactions,
    SUM(is_fraud) AS nb_fraudes,
    ROUND(1.0 * SUM(is_fraud) / COUNT(*), 4) AS taux_fraude
FROM transactions
GROUP BY cc_num
HAVING nb_fraudes > 0
ORDER BY taux_fraude DESC
LIMIT 10
"""

# Exécuter la requête
result = pd.read_sql_query(query, conn)

# Afficher résultat
print(result)