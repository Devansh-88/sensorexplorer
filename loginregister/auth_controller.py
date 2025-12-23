import bcrypt
from database import get_db_connection


def login_user(username, password):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT password FROM users WHERE username = ?', (username,))
        result = cursor.fetchone()
        conn.close()
        
        if result:
            stored_hashed_password = result[0]
            if bcrypt.checkpw(password.encode('utf-8'), stored_hashed_password):
                return True
        return False 



def register_user(username, email, password):
    hashed=bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute('INSERT INTO users (username, email, password) VALUES (?, ?, ?)', 
                       (username, email, hashed))
        conn.commit()
        conn.close()
        return True
    
    except Exception as e:
        print(f"Error registering user: {e}")
        return False
    
    





       
    