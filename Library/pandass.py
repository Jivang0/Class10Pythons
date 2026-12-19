import pandas as pd 
data ={
    "Name":["Ram","Sita", "Hari"],
    "Age":[20,21,19]
}
df = pd.DataFrame(data)
# print(df)
print(df.shape)
print(df.info())

