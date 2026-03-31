import pandas as pd
import sqlite3
import os
import argparse
from pathlib import Path

def clean_and_merge(order_file=None, customer_file=None, db_file=None):
    # File paths - 支持环境变量和参数
    if order_file is None:
        order_file = os.environ.get('ORDER_FILE', r"F:\CUHKSZ\6318\hands-on L10\order.txt")
    if customer_file is None:
        customer_file = os.environ.get('CUSTOMER_FILE', r"F:\CUHKSZ\6318\hands-on L10\customer.txt")
    if db_file is None:
        db_file = os.environ.get('DB_FILE', "merged_data.db")
    
    # 1. Read the two data files
    print("Reading data files...")
    orders_df = pd.read_csv(order_file)
    customers_df = pd.read_csv(customer_file)
    
    print(f"\nOriginal Orders ({len(orders_df)} rows):")
    print(orders_df)
    print(f"\nOriginal Customers ({len(customers_df)} rows):")
    print(customers_df)
    
    # 2. Clean duplicates
    print("\n\nCleaning duplicates...")
    orders_before = len(orders_df)
    orders_df = orders_df.drop_duplicates()
    orders_after = len(orders_df)
    print(f"Removed {orders_before - orders_after} duplicate order(s)")
    
    customers_before = len(customers_df)
    customers_df = customers_df.drop_duplicates()
    customers_after = len(customers_df)
    print(f"Removed {customers_before - customers_after} duplicate customer(s)")
    
    # 3. Convert all amount values to CNY
    print("\n\nConverting amounts to CNY...")
    conversion_rates = {
        'USD': 6.9,
        'EUR': 7.5,
        'CNY': 1.0,
        'JPY': 0.05
    }
    
    orders_df['amount_cny'] = orders_df.apply(
        lambda row: row['amount'] * conversion_rates[row['currency']], 
        axis=1
    )
    print("Amounts converted successfully!")
    print(orders_df)
    
    # 4. Connect order data and customer data on 'customer_id'
    print("\n\nMerging order and customer data...")
    merged_df = pd.merge(orders_df, customers_df, on='customer_id', how='inner')
    print(f"Merged data ({len(merged_df)} rows):")
    print(merged_df)
    
    # 5. Write merged data to SQLite database
    print("\n\nWriting to SQLite database...")
    conn = sqlite3.connect(db_file)
    
    # Write merged data
    merged_df.to_sql('merged_orders', conn, if_exists='replace', index=False)
    print("Merged data saved to 'merged_orders' table")
    
    # 6. Create summary table: average 'amount_cny' by region
    print("\n\nCreating summary table...")
    summary_df = merged_df.groupby('region')['amount_cny'].agg(
        avg_amount_cny='mean',
        total_orders='count'
    ).reset_index()
    
    # Round to 2 decimal places
    summary_df['avg_amount_cny'] = summary_df['avg_amount_cny'].round(2)
    
    print("Summary by region:")
    print(summary_df)
    
    # Write summary to database
    summary_df.to_sql('summary_by_region', conn, if_exists='replace', index=False)
    print("Summary saved to 'summary_by_region' table")
    
    conn.close()
    print(f"\n\nAll data saved to database: {db_file}")
    
    return merged_df, summary_df

if __name__ == "__main__":
    # 命令行参数解析
    parser = argparse.ArgumentParser(description='清洗并合并订单和客户数据')
    parser.add_argument('--order', help='订单数据文件路径')
    parser.add_argument('--customer', help='客户数据文件路径')
    parser.add_argument('--db', help='数据库文件路径')
    args = parser.parse_args()

    # 运行清洗和合并
    try:
        merged_data, summary = clean_and_merge(
            order_file=args.order,
            customer_file=args.customer,
            db_file=args.db
        )
        print("\n✅ 数据处理完成！")
    except FileNotFoundError as e:
        print(f"\n❌ 错误: 找不到文件 - {e}")
        print("\n提示:")
        print("- 检查文件路径是否正确")
        print("- 确保数据文件存在")
        print("- 可以使用 --order 和 --customer 参数指定文件路径")
        exit(1)
    except Exception as e:
        print(f"\n❌ 发生错误: {e}")
        exit(1)
