
def initTables(cursor, conn):
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS videos_pipeline (
            id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
            status TEXT NOT NULL,
            title TEXT,
            description TEXT,
            uploaded_at DATE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
