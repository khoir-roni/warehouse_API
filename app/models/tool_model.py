from app.database import db

class ToolModel:
    @staticmethod
    def get_all_tools():
        query = "SELECT * FROM barang ORDER BY id ASC"
        return db.execute_query(query, fetch_all=True)

    @staticmethod
    def search_tools(keyword):
        query = "SELECT * FROM barang WHERE nama_barang ILIKE %s"
        return db.execute_query(query, (f"%{keyword}%",), fetch_all=True)

    @staticmethod
    def add_tool(data):
        # Check if item exists
        check_query = """
            SELECT jumlah FROM barang 
            WHERE nama_barang = %s AND lemari = %s AND lokasi = %s
        """
        existing = db.execute_query(check_query, 
                                    (data['nama_barang'], data['lemari'], data['lokasi']), 
                                    fetch_one=True)

        if existing:
            update_query = """
                UPDATE barang SET jumlah = jumlah + %s 
                WHERE nama_barang = %s AND lemari = %s AND lokasi = %s
            """
            db.execute_query(update_query, 
                             (data['jumlah'], data['nama_barang'], data['lemari'], data['lokasi']), 
                             commit=True)
        else:
            insert_query = """
                INSERT INTO barang (nama_barang, jumlah, lemari, lokasi) 
                VALUES (%s, %s, %s, %s)
            """
            db.execute_query(insert_query, 
                             (data['nama_barang'], data['jumlah'], data['lemari'], data['lokasi']), 
                             commit=True)
        
        # Log History
        ToolModel.log_history(data, "Tambah Barang")
        return True

    @staticmethod
    def update_stock(data, is_taking=True):
        # Logic for "Ambil Barang" (Taking items)
        check_query = """
            SELECT jumlah FROM barang 
            WHERE nama_barang = %s AND lemari = %s AND lokasi = %s
        """
        item = db.execute_query(check_query, 
                                (data['nama_barang'], data['lemari'], data['lokasi']), 
                                fetch_one=True)
        
        if not item:
            raise ValueError("Barang tidak ditemukan")
        
        current_stock = item['jumlah']
        amount_to_take = data['jumlah']

        if is_taking and current_stock < amount_to_take:
            raise ValueError("Stok tidak mencukupi")

        new_stock = current_stock - amount_to_take if is_taking else current_stock + amount_to_take

        update_query = """
            UPDATE barang SET jumlah = %s 
            WHERE nama_barang = %s AND lemari = %s AND lokasi = %s
        """
        db.execute_query(update_query, 
                         (new_stock, data['nama_barang'], data['lemari'], data['lokasi']), 
                         commit=True)
        
        ToolModel.log_history(data, "Ambil Barang" if is_taking else "Taruh Barang")
        return new_stock

    @staticmethod
    def delete_tool(data):
        query = "DELETE FROM barang WHERE nama_barang = %s AND lemari = %s AND lokasi = %s"
        return db.execute_query(query, 
                                (data['nama_barang'], data['lemari'], data['lokasi']), 
                                commit=True)

    @staticmethod
    def log_history(data, action):
        query = """
            INSERT INTO history_barang (nama_barang, jumlah, lemari, lokasi, aksi, username, waktu) 
            VALUES (%s, %s, %s, %s, %s, %s, NOW())
        """
        db.execute_query(query, 
                         (data['nama_barang'], data['jumlah'], data['lemari'], 
                          data['lokasi'], action, data['username']), 
                         commit=True)