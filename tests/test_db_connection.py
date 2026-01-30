import unittest
import psycopg2
from psycopg2 import OperationalError

class TestPostgresConnection(unittest.TestCase):

    def setUp(self):
        """Setup dijalankan sebelum setiap test"""
        self.db_params = {
            "dbname": "gudang",
            "user": "postgres",
            "password": "123456", # Sesuaikan
            "host": "localhost",
            "port": "5432"
        }
        self.conn = None

    def tearDown(self):
        """TearDown dijalankan setelah setiap test (membersihkan koneksi)"""
        if self.conn:
            self.conn.close()

    def test_connection_is_successful(self):
        """Test 1: Memastikan koneksi berhasil dibuat"""
        try:
            self.conn = psycopg2.connect(**self.db_params)
            self.assertIsNotNone(self.conn)
            print("\n[TEST 1] Koneksi Sukses -> OK")
        except OperationalError as e:
            self.fail(f"Koneksi database gagal: {e}")

    def test_query_execution(self):
        """Test 2: Memastikan bisa menjalankan query (SELECT 1)"""
        try:
            self.conn = psycopg2.connect(**self.db_params)
            cursor = self.conn.cursor()
            
            cursor.execute("SELECT 1")
            result = cursor.fetchone()
            
            self.assertEqual(result[0], 1)
            cursor.close()
            print("[TEST 2] Query Eksekusi -> OK")
        except Exception as e:
            self.fail(f"Query gagal dieksekusi: {e}")

if __name__ == '__main__':
    unittest.main()
    
# python -m unittest tests/test_db_connection.py