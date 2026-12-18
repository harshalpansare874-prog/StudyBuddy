import sqlite3

def get_connection():
    connection = sqlite3.connect("studybuddy.db")
    connection.execute("PRAGMA foreign_keys = ON")
    return connection

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()
    conn.execute("PRAGMA foreign_keys = ON")

    cursor.execute("""CREATE TABLE IF NOT EXISTS documents (
    document_id TEXT PRIMARY KEY,
    file_name TEXT,
    file_size INTEGER,
    total_pages INTEGER,
    total_chunks INTEGER
);""")

    cursor.execute("""CREATE TABLE IF NOT EXISTS chunks (
    chunk_id INTEGER PRIMARY KEY,
    document_id TEXT,
    page INTEGER,
    text TEXT
    );""")
    conn.commit()
    conn.close()

def insert_document(document_id, file_name, file_size, total_pages, total_chunks):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""INSERT INTO documents (document_id, file_name, file_size, total_pages, total_chunks) 
    VALUES (?,?,?,?,?)""", (document_id, file_name, file_size, total_pages, total_chunks))
    conn.commit()
    conn.close()

def insert_chunks(document_id, chunks):
    conn = get_connection()
    cursor = conn.cursor()
    collection = [
    (document_id, chunk["page"], chunk["text"])
    for chunk in chunks
]
    cursor.executemany("""INSERT INTO chunks (document_id, page, text) 
    VALUES (?,?,?)""", collection)
    conn.commit()
    conn.close()

def get_chunks(document_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""SELECT page, text FROM chunks WHERE document_id = ?""", (document_id,))
    chunks = cursor.fetchall()

    chunk_list = []
    for page, chunk in chunks:
        chunk_list.append({"page":page, "text":chunk})

    conn.close()
    return chunk_list




