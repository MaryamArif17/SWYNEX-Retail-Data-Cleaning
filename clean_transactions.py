import pandas as pd

#Loading the File
df = pd.read_csv("retail-sales-raw.csv")

#Displaying the first five rows

print(df.head())

#Displaying the number of rows and columns

print("Dataset Rows and Columns:" ,df.shape)

# Displaying the duplicate values 

print("Number of Duplicate Rows:" ,df.duplicated().sum())

#How many records have an order ID appearing more than once?

counts = df["order_id"].value_counts()
repeating = counts[counts > 1]

print(repeating)

#Removing the duplicates 

without_duplicates = df.drop_duplicates().copy()
print(without_duplicates.shape)

#Converting date to correct format 

without_duplicates['date'] = pd.to_datetime(without_duplicates['date'], errors = 'coerce' )

nat_count = without_duplicates['date'].isna().sum()

print(nat_count)

# Which records have missing prices?

nan_price = without_duplicates['unit_price'].isna().sum()

print(nan_price)


# Display records with missing unit prices

missing_price_records = without_duplicates[without_duplicates['unit_price'].isna()]

print(missing_price_records)


quarantined_records = without_duplicates[(without_duplicates['unit_price'].isna())
                                         | (without_duplicates['date'].isna())]

print(quarantined_records.shape)


valid_records = without_duplicates[
    without_duplicates['unit_price'].notna() &
    without_duplicates['date'].notna()
].copy()

print("Valid records:", valid_records.shape)

#Standarizing Column names 
valid_records['category'] = (valid_records['category']
                             .str.strip()
                             .str.title())

print(valid_records)


#Calculating the Revenue

Revenue = (
    valid_records[valid_records['returned']== 0]['quantity']*
            valid_records[valid_records['returned']== 0]['unit_price']
            ).sum()

print(Revenue)

print(valid_records['returned'].value_counts())
print(valid_records['category'].value_counts())


#downloading the results

quarantined_records.to_csv('quarantined_records.csv', index=False)
valid_records.to_csv('cleaned_transactions.csv', index=False)


with open("quality_log.txt", "w") as file:
    file.write("DATA QUALITY LOG\n")
    file.write("================\n\n")

    file.write("Original records: 525\n")
    file.write("Duplicate copies removed: 25\n")
    file.write("Records after deduplication: 500\n")
    file.write("Invalid dates: 10\n")
    file.write("Missing unit prices: 8\n")
    file.write("Quarantined records: 17\n")
    file.write("Valid records: 483\n")
    file.write("Returned records: 39\n")
    file.write("Non-returned records: 444\n")
    file.write("Total revenue: 699180\n")
