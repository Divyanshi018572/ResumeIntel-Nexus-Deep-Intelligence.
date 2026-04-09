import sqlite3
import json
from datetime import datetime

DB_PATH = "data/database/resume_intel.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            candidate_name TEXT,
            jd_title TEXT,
            analysis_json TEXT,
            resume_text TEXT,
            timestamp DATETIME
        )
    ''')
    conn.commit()
    conn.close()

def save_report(candidate_name, jd_title, analysis_json, resume_text):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO reports (candidate_name, jd_title, analysis_json, resume_text, timestamp)
        VALUES (?, ?, ?, ?, ?)
    ''', (candidate_name, jd_title, json.dumps(analysis_json), resume_text, datetime.now()))
    conn.commit()
    conn.close()

def get_all_reports():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT id, candidate_name, jd_title, timestamp FROM reports ORDER BY timestamp DESC')
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_report_by_id(report_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT candidate_name, jd_title, analysis_json, resume_text FROM reports WHERE id = ?', (report_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return {
            "name": row[0],
            "jd": row[1],
            "analysis": json.loads(row[2]),
            "resume_text": row[3]
        }
    return None
