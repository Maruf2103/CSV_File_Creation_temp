import pandas as pd
import numpy as np


n = 500


age = np.random.randint(18, 60, n)
income = np.random.randint(20000, 120000, n)
score = np.random.uniform(1.0, 10.0, n)


placed = (score > 5).astype(int)


df = pd.DataFrame({
    'age': age,
    'income': income,
    'score': score,
    'placed': placed
})

# Save CSV
df.to_csv("classification_dataset1.csv", index=False)

df.head()
