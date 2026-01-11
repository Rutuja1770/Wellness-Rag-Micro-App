import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="9561997731",
        database="yoga_rag"
    )

def log_query(query, context, response, safety_flag):
    conn = get_connection()
    cursor = conn.cursor()

    sql = """
    INSERT INTO query_logs (user_query, retrieved_context, response, safety_flag)
    VALUES (%s, %s, %s, %s)
    """
    cursor.execute(sql, (query, context, response, safety_flag))
    conn.commit()

    cursor.close()
    conn.close()
