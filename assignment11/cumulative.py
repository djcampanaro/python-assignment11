
import matplotlib.pyplot as plt
import pandas as pd
import sqlite3


with sqlite3.connect('../db/lesson.db') as conn:
    conn.execute("PRAGMA foreign_keys = ON;")

    query = """
    SELECT o.order_id, SUM(price * quantity) total_price
    FROM orders o
    JOIN line_items l ON o.order_id = l.order_id 
    JOIN products p ON l.product_id = p.product_id 
    GROUP BY o.order_id
    """

    df = pd.read_sql_query(query, conn)
  
    # def cumulative(row):
    #     totals_above = df['total_price'][0:row.name+1]
    #     return totals_above.sum()

    # df['cumulative'] = df.apply(cumulative, axis=1)

    df['cumulative'] = df['total_price'].cumsum()
    
    df.plot(x='order_id', y='cumulative', kind='line', title='Cumulative Price Over Order History')
    plt.xlabel('Order History')
    plt.ylabel('Cumulative Prices')
    plt.show()
