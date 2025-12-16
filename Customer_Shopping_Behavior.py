# %%
# Loading the dataset using pandas

import pandas as pd

df = pd.read_csv('customer_shopping_behavior.csv')

# %%
df.head()

# %%
df.info()

# %%
# Summary statistics using .describe()
df.describe(include='all')

# %%
# Checking if missing data or null values are present in the dataset

df.isnull().sum()

# %%
# Imputing missing values in Review Rating column with the median rating of the product category

df['Review Rating'] = df.groupby('Category')['Review Rating'].transform(lambda x: x.fillna(x.median()))

# %%
df.isnull().sum()

# %%
# Renaming columns according to snake casing for better readability and documentation

df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(' ','_')
df = df.rename(columns={'purchase_amount_(usd)':'purchase_amount'})

# %%
df.columns

# %%
# create a new column age_group
labels = ['Young Adult', 'Adult', 'Middle-aged', 'Senior']
df['age_group'] = pd.qcut(df['age'], q=4, labels = labels)

# %%
df[['age','age_group']].head(10)

# %%
# create new column purchase_frequency_days

frequency_mapping = {
    'Fortnightly': 14,
    'Weekly': 7,
    'Monthly': 30,
    'Quarterly': 90,
    'Bi-Weekly': 14,
    'Annually': 365,
    'Every 3 Months': 90
}

df['purchase_frequency_days'] = df['frequency_of_purchases'].map(frequency_mapping)

# %%
df[['purchase_frequency_days','frequency_of_purchases']].head(10)

# %%
df[['discount_applied','promo_code_used']].head(10)

# %%
df[['discount_applied','promo_code_used']].head(10)

# %%
# Dropping promo code used column

df = df.drop('promo_code_used', axis=1)

# %%
df.columns

# %% [markdown]
# ## Connecting Python script to PostgreSQL

# %%
!pip install psycopg2-binary sqlalchemy

# %%
from sqlalchemy import create_engine

username = "postgres"
password = "Yuss_2004"
host = "localhost"
port = "5432"
database = "customer_behavior"

engine = create_engine(
    f"postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}"
)

df.to_sql(
    name="customer",
    con=engine,
    if_exists="replace",
    index=False
)

print("Data loaded successfully")


# %% [markdown]
# ## Code for MySQL

# %%
!pip install pymysql sqlalchemy

# %%
from sqlalchemy import create_engine

# MySQL connection
username = "root"
password = "Yuss_2004"
host = "localhost"
port = "3306"
database = "customer_behavior"

engine = create_engine(f"mysql+pymysql://{username}:{password}@{host}:{port}/{database}")

# Write DataFrame to MySQL
table_name = "customer"   # choose any table name
df.to_sql(table_name, engine, if_exists="replace", index=False)

# Read back sample
pd.read_sql("SELECT * FROM customer LIMIT 5;", engine)


