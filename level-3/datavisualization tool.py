import pandas as pd
import plotly.express as px


filename = input("Enter the CSV file name (with extension): ")

try:
    df = pd.read_csv(filename)
    print("\n Dataset loaded successfully!!!")
    print("\nColumns in the dataset:")
    print(list(df.columns))

    
    print("\nChoose a visualization type:")
    print("1. Scatter Plot")
    print("2. Bar Chart")
    print("3. Line Chart")
    print("4. Histogram")
    choice = int(input("Enter your choice (1–4): "))

    
    x_col = input("\nEnter the column name for X-axis: ")
    y_col = input("Enter the column name for Y-axis: ")

    
    if choice == 1:
        fig = px.scatter(df, x=x_col, y=y_col, title=f"Scatter Plot of {x_col} vs {y_col}")
    elif choice == 2:
        fig = px.bar(df, x=x_col, y=y_col, title=f"Bar Chart of {x_col} vs {y_col}")
    elif choice == 3:
        fig = px.line(df, x=x_col, y=y_col, title=f"Line Chart of {x_col} vs {y_col}")
    elif choice == 4:
        fig = px.histogram(df, x=x_col, title=f"Histogram of {x_col}")
    else:
        print(" Invalid choice!")
        exit()

    
    fig.show()

except FileNotFoundError:
    print(" File not found. Please check the file name and try again.")
except Exception as e:
    print(f" Error: {e}")