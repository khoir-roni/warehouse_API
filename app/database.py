import psycopg2
from psycopg2.extras import RealDictCursor
from flask import current_app, g

class Database:
    def get_db(self):
        if 'db' not in g:
            try:
                g.db = psycopg2.connect(
                    dbname=current_app.config['DB_NAME'],
                    user=current_app.config['DB_USER'],
                    password=current_app.config['DB_PASS'],
                    host=current_app.config['DB_HOST'],
                    port=current_app.config['DB_PORT']
                )
            except psycopg2.Error as e:
                print(f"Database connection error: {e}")
                return None
        return g.db

    def close_db(self, e=None):
        db = g.pop('db', None)
        if db is not None:
            db.close()

    def execute_query(self, query, params=(), fetch_one=False, fetch_all=False, commit=False):
        conn = self.get_db()
        if not conn:
            raise Exception("Database connection failed")
        
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        try:
            cursor.execute(query, params)
            
            if commit:
                conn.commit()
                return True
            
            if fetch_one:
                return cursor.fetchone()
            
            if fetch_all:
                return cursor.fetchall()
                
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            cursor.close()

# Singleton instance
db = Database()