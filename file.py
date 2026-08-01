import pandas as py
data = {
    "name": ["Ali", "Sara", "Zain", "Hina", "Ahmed", "Ali"],   
    "age": [25, 30, None, 28, 22, 25],                        
    "score": [90, 35, 70, None, 60, 90] }    
df = py.DataFrame(data)
print("==shape==")
print(df.shape)
print("==info==")
print(df.info())
print("==null==")
print(df.isnull())
print("==sum==")
w = df["age"] = df["age"].fillna(df["age"].sum())
print(w)
print("=drop==")
print(df.dropna(subset =["score"]))
print("==duplicate==")
print(df.duplicated())
print("==drop-duplicate==")
print(df.drop_duplicates)
print("==marks==")
passed = df[df["score"]>=50]
result = passed[["name", "score"]]
print(result)

