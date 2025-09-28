def addNewVideo(cursor, conn):
    cursor.execute('''
        INSERT INTO videos_pipeline (status, title, description, uploaded_at)
        VALUES (%s, %s, %s, %s)
        RETURNING id
    ''', ("TODO", None, None, None))
    novo_id = cursor.fetchone()[0]
    conn.commit()
    return novo_id

def getAllTodoVideos(cursor, conn):
    cursor.execute('''
        SELECT * FROM videos_pipeline
        WHERE status = %s
    ''', ('TODO',))
    resultados = cursor.fetchall()
    return resultados

def getVideosToUpload(cursor, uploads_limit_per_day):
    query = '''
        SELECT *
        FROM videos_pipeline
        WHERE status = 'DONE' AND uploaded_at IS NULL
        LIMIT GREATEST(0, %s - (
            SELECT COUNT(*)
            FROM videos_pipeline
            WHERE uploaded_at = CURRENT_DATE
        ))
    '''
    cursor.execute(query, (uploads_limit_per_day,))
    resultados = cursor.fetchall()
    return resultados

def updateVideoById(cursor, conn, id, new_data):
    cursor.execute('''
        UPDATE videos_pipeline
        SET title = %s,
            description = %s,
            uploaded_at = %s
        WHERE id = %s
    ''', (new_data['title'], new_data['description'], new_data['uploaded_at'], id))
    conn.commit()
    return

def updateStatusById(cursor, conn, id, status):
    cursor.execute('''
        UPDATE videos_pipeline
        SET status = %s
        WHERE id = %s
    ''', (status, id))
    conn.commit()
    return

def updateStatusAndUploadedAtById(cursor, conn, id, status, uploaded_at):
    cursor.execute('''
        UPDATE videos_pipeline
        SET status = %s,
        uploaded_at = %s
        WHERE id = %s
    ''', (status, uploaded_at, id))
    conn.commit()
    return