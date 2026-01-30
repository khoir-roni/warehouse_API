import psycopg2
import sys

# Konfigurasi Database (Sesuaikan dengan .env atau setting Anda)
DB_CONFIG = {
    "dbname": "gudang",
    "user": "postgres",
    "password": "123456",  # Sesuaikan password Anda
    "host": "localhost",
    "port": "5432"
}

def check_connection():
    print(f"[-] Mencoba menghubungkan ke database '{DB_CONFIG['dbname']}'...")
    
    conn = None
    try:
        # Mencoba connect
        conn = psycopg2.connect(**DB_CONFIG)
        
        # Membuat cursor untuk test query sederhana
        cur = conn.cursor()
        cur.execute("SELECT version();")
        db_version = cur.fetchone()
        
        print("\n[SUCCESS] Koneksi Berhasil!")
        print(f"[INFO] Versi Database: {db_version[0]}")
        
        cur.close()
        
    except psycopg2.OperationalError as e:
        print(f"\n[ERROR] Gagal terhubung ke database.")
        print(f"Detail Error: {e}")
        sys.exit(1)
        
    except Exception as e:
        print(f"\n[ERROR] Terjadi kesalahan lain: {e}")
        sys.exit(1)
        
    finally:
        if conn:
            conn.close()
            print("[-] Koneksi ditutup.")

if __name__ == "__main__":
    check_connection()
# python check_db.py