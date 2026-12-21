from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required
from app.extensions import db
from app.models import Category, Product
from app.routes.auth_jwt_routes import role_required

advanced_bp = Blueprint('advanced', __name__, url_prefix='/api/v1/advanced')

@advanced_bp.route('/products', methods=['GET'])
@jwt_required()
def get_products():
    """
    Daftar produk dengan pagination & search
    ---
    tags:
      - Advanced Products (Frontend)
    security:
      - BearerAuth: []
    parameters:
      - name: page
        in: query
        schema: {type: integer, default: 1}
      - name: per_page
        in: query
        schema: {type: integer, default: 5}
      - name: search
        in: query
        schema: {type: string}
    responses:
      200:
        description: Berhasil mengambil produk
    """
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 5, type=int)
    search = (request.args.get('search') or '').strip()

    query = Product.query.join(Category)
    if search:
        like_term = f"%{search}%"
        query = query.filter(
            db.or_(Product.name.ilike(like_term), Category.name.ilike(like_term))
        )

    pagination = query.order_by(Product.id.desc()).paginate(page=page, per_page=per_page, error_out=False)

    return jsonify({
        "status": "success",
        "data": [item.to_dict() for item in pagination.items],
        "pagination": {
            "current_page": pagination.page,
            "per_page": pagination.per_page,
            "total_pages": pagination.pages or 1,
            "total_items": pagination.total
        }
    }), 200

@advanced_bp.route('/products/transaction-demo', methods=['POST'])
@jwt_required()
@role_required('admin')
def create_product_transaction():
    data = request.get_json(silent=True) or {}
    category_name = (data.get('category_name') or '').strip()
    product_name = (data.get('product_name') or '').strip()
    price = data.get('price')

    if len(category_name) < 3 or len(product_name) < 3 or price is None or float(price) < 100:
        return jsonify({"status": "fail", "message": "Kategori & nama produk min. 3 karakter, harga min. Rp 100"}), 400

    try:
        category = Category.query.filter(db.func.lower(Category.name) == category_name.lower()).first()
        if not category:
            category = Category(name=category_name)
            db.session.add(category)
            db.session.flush()

        product = Product(name=product_name, price=float(price), category_id=category.id)
        db.session.add(product)
        db.session.commit()
        return jsonify({
            "status": "success",
            "message": "Produk berhasil disimpan",
            "data": product.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)}), 500

@advanced_bp.route('/products/transaction-demo/<int:product_id>', methods=['PUT'])
@jwt_required()
@role_required('admin')
def update_product(product_id):
    product = Product.query.get(product_id)
    if not product:
        return jsonify({"status": "fail", "message": "Produk tidak ditemukan"}), 404

    data = request.get_json(silent=True) or {}
    category_name = (data.get('category_name') or '').strip()
    product_name = (data.get('product_name') or '').strip()
    price = data.get('price')

    if len(category_name) < 3 or len(product_name) < 3 or price is None or float(price) < 100:
        return jsonify({"status": "fail", "message": "Kategori & nama produk min. 3 karakter, harga min. Rp 100"}), 400

    try:
        category = Category.query.filter(db.func.lower(Category.name) == category_name.lower()).first()
        if not category:
            category = Category(name=category_name)
            db.session.add(category)
            db.session.flush()

        product.name = product_name
        product.price = float(price)
        product.category_id = category.id
        db.session.commit()
        return jsonify({
            "status": "success",
            "message": "Produk berhasil diperbarui",
            "data": product.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)}), 500

@advanced_bp.route('/products/transaction-demo/<int:product_id>', methods=['DELETE'])
@jwt_required()
@role_required('admin')
def delete_product(product_id):
    product = Product.query.get(product_id)
    if not product:
        return jsonify({"status": "fail", "message": "Produk tidak ditemukan"}), 404

    db.session.delete(product)
    db.session.commit()
    return jsonify({"status": "success", "message": f"Produk #{product_id} berhasil dihapus"}), 200