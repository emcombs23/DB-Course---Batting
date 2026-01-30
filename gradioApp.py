import sqlite3
import gradio as gr
import pandas as pd

def getRecords():
    conn = sqlite3.connect('baseball.db')
    cursor = conn.cursor()

    query = '''
        SELECT DISTINCT playerID
        FROM batting
        WHERE yearID = 1976 AND teamID = 'PHI';
    '''

    cursor.execute(query)

    records = cursor.fetchall()
    conn.close()
    result = []
    for record in records:
        result.append(record[0])
    return result
players = getRecords()
print(players,len(players))