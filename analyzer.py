
import pandas as pd

# ==============================
# LOAD DATA
# ==============================
# Read CSV file
df = pd.read_csv("Walmart_Sales.csv")

# Convert Date column to proper datetime format
df["Date"] = pd.to_datetime(df["Date"], dayfirst=True)


# ==============================
# BASIC INFO FUNCTION
# ==============================
def basic_info():
    print("\n--- BASIC INFO ---")
    print("First 5 rows:")
    print(df.head())

    print("\nColumns:")
    print(df.columns)

    print("\nInfo:")
    print(df.info())


# ==============================
# SUMMARY STATISTICS
# ==============================
def summary():
    print("\n--- SUMMARY ---")
    print(df.describe())

    print("\nMissing values:")
    print(df.isnull().sum())


# ==============================
# TOP SALES
# ==============================
def top_sales():
    print("\n--- TOP 5 SALES ---")
    print(df.sort_values("Weekly_Sales", ascending=False).head())


# ==============================
# AVERAGE SALES PER STORE
# ==============================
def avg_sales_store():
    print("\n--- AVERAGE SALES PER STORE ---")
    print(df.groupby("Store")["Weekly_Sales"].mean())


# ==============================
# HOLIDAY ANALYSIS
# ==============================
def holiday_analysis():
    print("\n--- HOLIDAY vs NON-HOLIDAY ---")
    print(df.groupby("Holiday_Flag")["Weekly_Sales"].mean())


# ==============================
# TIME-BASED ANALYSIS
# ==============================
def sales_over_time():
    print("\n--- SALES OVER TIME ---")
    print(df.groupby("Date")["Weekly_Sales"].sum().head())


# ==============================
# COLUMN ANALYSIS (USER INPUT)
# ==============================
def column_analysis():
    col = input("\nEnter column name: ")

    # Check if column exists
    if col in df.columns:
        print(f"\n--- ANALYSIS OF {col} ---")
        print(df[col].describe())
    else:
        print("Invalid column name")


# ==============================
# MENU SYSTEM (IMPORTANT)
# ==============================
def menu():
    while True:
        print("\n====== CSV ANALYZER MENU ======")
        print("1. Basic Info")
        print("2. Summary Statistics")
        print("3. Top Sales")
        print("4. Average Sales per Store")
        print("5. Holiday Analysis")
        print("6. Sales Over Time")
        print("7. Column Analysis")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            basic_info()
        elif choice == "2":
            summary()
        elif choice == "3":
            top_sales()
        elif choice == "4":
            avg_sales_store()
        elif choice == "5":
            holiday_analysis()
        elif choice == "6":
            sales_over_time()
        elif choice == "7":
            column_analysis()
        elif choice == "0":
            print("Exiting... Bye.")
            break
        else:
            print("Invalid choice. Try again.")


# ==============================
# RUN PROGRAM
# ==============================
menu()