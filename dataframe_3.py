import pandas as pd
data = [[11, 10], [100, 200], [300, 13]]
df = pd.DataFrame(data, columns=['Site', 'Age'])
print(df.index)
