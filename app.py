from flask import Flask, render_template
import sqlite3
import os
from pathlib import Path

app = Flask(__name__)

# Database path
DB_FILE = os.path.join(os.path.dirname(__file__), 'merged_data.db')

def get_db_connection():
    """Create a database connection."""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def get_orders():
    """Retrieve all orders from the database."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM merged_orders')
    orders = cursor.fetchall()
    conn.close()
    return orders

def get_summary():
    """Retrieve summary data by region."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM summary_by_region ORDER BY region')
    summary = cursor.fetchall()
    conn.close()
    return summary

@app.route('/')
def index():
    """Main page showing orders and summary tables."""
    try:
        orders = get_orders()
        summary = get_summary()
        return render_template('index.html', orders=orders, summary=summary)
    except sqlite3.OperationalError as e:
        return render_template('index.html', error=str(e), orders=None, summary=None)

@app.route('/refresh')
def refresh():
    """Endpoint for manual refresh."""
    try:
        orders = get_orders()
        summary = get_summary()
        return render_template('index.html', orders=orders, summary=summary)
    except sqlite3.OperationalError as e:
        return render_template('index.html', error=str(e), orders=None, summary=None)

if __name__ == '__main__':
    # Create templates directory if it doesn't exist
    templates_dir = os.path.join(os.path.dirname(__file__), 'templates')
    if not os.path.exists(templates_dir):
        os.makedirs(templates_dir)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
