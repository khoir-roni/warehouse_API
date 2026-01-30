from flask import Blueprint, request, jsonify
from app.models.tool_model import ToolModel

tool_bp = Blueprint('tools', __name__)

@tool_bp.route('/get_barang', methods=['GET'])
def get_barang():
    try:
        tools = ToolModel.get_all_tools()
        return jsonify(tools), 200
    except Exception as e:
        return jsonify({"message": str(e)}), 500

@tool_bp.route('/search_barang', methods=['GET'])
def search_barang():
    query = request.args.get('q', '')
    try:
        tools = ToolModel.search_tools(query)
        return jsonify(tools), 200
    except Exception as e:
        return jsonify({"message": str(e)}), 500

@tool_bp.route('/add_barang', methods=['POST'])
def add_barang():
    data = request.get_json()
    # Validation
    required = ['nama_barang', 'jumlah', 'lemari', 'lokasi', 'username']
    if not all(k in data for k in required):
        return jsonify({"message": "Data tidak lengkap"}), 400
    
    try:
        ToolModel.add_tool(data)
        return jsonify({"message": "Barang berhasil ditambahkan"}), 201
    except Exception as e:
        return jsonify({"message": str(e)}), 500

@tool_bp.route('/update_barang', methods=['POST'])
def update_barang():
    # Used for "Ambil Barang" logic
    data = request.get_json()
    try:
        new_stock = ToolModel.update_stock(data, is_taking=True)
        return jsonify({"message": "Berhasil", "sisa_stok": new_stock}), 200
    except ValueError as e:
        return jsonify({"message": str(e)}), 400
    except Exception as e:
        return jsonify({"message": "Server error"}), 500

@tool_bp.route('/delete_barang', methods=['DELETE'])
def delete_barang():
    data = request.get_json()
    try:
        ToolModel.delete_tool(data)
        return jsonify({"message": "Barang dihapus"}), 200
    except Exception as e:
        return jsonify({"message": str(e)}), 500