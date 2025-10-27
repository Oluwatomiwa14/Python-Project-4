# Display all times-tables from 1 to 12
for table in range(1, 13):
    print(f"\n{table} times-table")  # Prints a header for each new table
    for multiplier in range(1, 13):
        print(f"{table} x {multiplier} = {table * multiplier}")

