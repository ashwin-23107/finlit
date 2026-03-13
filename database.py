import sqlite3
import os

DB_PATH = 'data.db'

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    c = conn.cursor()
    # Expenses table
    c.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL,
            description TEXT
        )
    ''')
    # Scores table (for quizzes)
    c.execute('''
        CREATE TABLE IF NOT EXISTS scores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            score INTEGER NOT NULL,
            date TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def get_dashboard_data():
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('SELECT SUM(amount) as total FROM expenses')
    row = c.fetchone()
    total_expenses = row['total'] if row['total'] else 0.0
    
    # Get last 5 expenses
    c.execute('SELECT * FROM expenses ORDER BY date DESC LIMIT 5')
    recent_expenses = c.fetchall()
    
    conn.close()
    return {
        'total_expenses': total_expenses,
        'recent_expenses': recent_expenses
    }

def add_expense(amount, category, date, description):
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('INSERT INTO expenses (amount, category, date, description) VALUES (?, ?, ?, ?)',
              (amount, category, date, description))
    conn.commit()
    conn.close()

def get_all_expenses():
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('SELECT * FROM expenses ORDER BY date DESC')
    expenses = c.fetchall()
    conn.close()
    return expenses

def save_quiz_score(score, date):
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('INSERT INTO scores (score, date) VALUES (?, ?)', (score, date))
    conn.commit()
    conn.close()
