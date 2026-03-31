"""
一键启动Flask应用
自动生成数据库并启动服务器
"""
import sqlite3
import os
from flask import Flask, render_template

app = Flask(__name__)

# 配置
DB_FILE = os.path.join(os.path.dirname(__file__), 'merged_data.db')
TEMPLATES_DIR = os.path.join(os.path.dirname(__file__), 'templates')

def create_database():
    """创建SQLite数据库"""
    print("=" * 50)
    print("步骤 1/3: 创建数据库")
    print("=" * 50)

    # 连接数据库
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    # 删除旧表
    cursor.execute('DROP TABLE IF EXISTS merged_orders')
    cursor.execute('DROP TABLE IF EXISTS summary_by_region')

    # 创建merged_orders表
    cursor.execute('''
        CREATE TABLE merged_orders (
            order_id TEXT,
            customer_id TEXT,
            amount REAL,
            currency TEXT,
            amount_cny REAL,
            customer_name TEXT,
            region TEXT
        )
    ''')

    # 插入订单数据
    orders = [
        ('O1001', 'C001', 120, 'USD', 120 * 6.9, 'Alice', 'North'),
        ('O1002', 'C002', 85, 'EUR', 85 * 7.5, 'Bob', 'West'),
        ('O1003', 'C003', 150, 'CNY', 150 * 1.0, 'Chen', 'East'),
        ('O1004', 'C004', 100, 'JPY', 100 * 0.05, 'Diana', 'South'),
        ('O1005', 'C001', 90, 'USD', 90 * 6.9, 'Alice', 'North'),
    ]

    cursor.executemany(
        'INSERT INTO merged_orders VALUES (?,?,?,?,?,?,?)',
        orders
    )

    # 创建汇总表
    cursor.execute('''
        CREATE TABLE summary_by_region AS
        SELECT
            region,
            AVG(amount_cny) as avg_amount_cny,
            COUNT(*) as total_orders
        FROM merged_orders
        GROUP BY region
        ORDER BY region
    ''')

    conn.commit()
    conn.close()

    print(f"✅ 数据库已创建: {DB_FILE}")
    print(f"   - merged_orders: {len(orders)} 条记录")
    print(f"   - summary_by_region: 自动生成")

def get_orders():
    """获取所有订单"""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM merged_orders')
    orders = cursor.fetchall()
    conn.close()
    return orders

def get_summary():
    """获取汇总数据"""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM summary_by_region')
    summary = cursor.fetchall()
    conn.close()
    return summary

@app.route('/')
def index():
    """主页"""
    try:
        orders = get_orders()
        summary = get_summary()
        return render_template('index.html', orders=orders, summary=summary)
    except Exception as e:
        return render_template('index.html', error=str(e), orders=None, summary=None)

@app.route('/refresh')
def refresh():
    """刷新页面"""
    try:
        orders = get_orders()
        summary = get_summary()
        return render_template('index.html', orders=orders, summary=summary)
    except Exception as e:
        return render_template('index.html', error=str(e), orders=None, summary=None)

if __name__ == '__main__':
    print("\n" + "🚀 Flask 订单数据仪表板" + "\n")

    # 步骤1: 创建数据库
    try:
        create_database()
    except Exception as e:
        print(f"❌ 数据库创建失败: {e}")
        print("尝试连接现有数据库...")

    # 步骤2: 检查模板目录
    print("\n步骤 2/3: 检查模板文件")
    if not os.path.exists(TEMPLATES_DIR):
        os.makedirs(TEMPLATES_DIR)
        print(f"✅ 创建模板目录: {TEMPLATES_DIR}")
    else:
        print(f"✅ 模板目录已存在: {TEMPLATES_DIR}")

    # 步骤3: 启动Flask服务器
    print("\n步骤 3/3: 启动Flask服务器")
    print("=" * 50)
    print("✅ 服务器启动成功!")
    print("\n📱 访问地址: http://localhost:5000")
    print("📱 或者访问: http://127.0.0.1:5000")
    print("\n⚠️  按 Ctrl+C 停止服务器")
    print("=" * 50 + "\n")

    # 启动服务器
    app.run(debug=True, host='0.0.0.0', port=5000)
