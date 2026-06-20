
import matplotlib.pyplot as plt
import pandas as pd
import sqlite3


# Task 1: Plotting with Pandas

DB_PATH = '../db/lesson.db'

with sqlite3.connect(DB_PATH) as conn:
    conn.execute("PRAGMA foreign_keys = ON;")

    query = """
    SELECT last_name, SUM(price * quantity) AS revenue 
    FROM employees e 
    JOIN orders o ON e.employee_id = o.employee_id 
    JOIN line_items l ON o.order_id = l.order_id 
    JOIN products p ON l.product_id = p.product_id 
    GROUP BY e.employee_id;
    """

    df = pd.read_sql_query(query, conn)
    print(df)
    df.plot(x='last_name', y='revenue', kind='bar', title='Revenue by Employee', color='blue')
    plt.xlabel('Employee Last Name')
    plt.ylabel('Total Revenue')
    plt.show()



