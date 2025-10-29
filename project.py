from numpy import astype
import pandas as pd
import plotly.express as px

df = pd.read_csv('dataset_stroke.csv')
print(df)

# print(df.dtypes)  # <-- ngecek tipe data nya apa saja

df['age'] = df['age'].astype(int) # <-- ganti tipe data age, jadi int

print(df.dtypes)  # <-- ngecek tipe data nya apa saja

print(df.isna().sum()) #<-- ngecek berapa data yg kosong

print(df.info())    # <-- ngecek berapa yg kosong

print(df.nunique()) # <-- ngecek nilai yg unik


print(df['work_type'].unique()) # <-- ngecek nilai-nilai yg ada pada kolom "work_type"
print(df['gender'].unique())
print(df['Residence_type'].unique())
print(df['smoking_status'].unique())




# # mengisi missing value makai mean (cara 1)
# x = df['bmi'].mean().astype(int)
# df.fillna({'bmi':x}, inplace=True)

# mengisi missing value makai mean (cara 2)
df['bmi'] = df['bmi'].fillna(round(df['bmi'].mean(), 1))
# df.isnull().sum()
print(df)

x = df['bmi'].sum()
print(x)

