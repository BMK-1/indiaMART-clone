from flask import Blueprint, request, jsonify
from ..models.order import Order
from ..models.user import User
from ..models.product import Product
from .. import db

orders_bp = Blueprint('orders', __name__)

@orders_bp.route('/orders', methods=['POST'])
def create_order():
    data = request.get_json()
    user_id = data.get('user_id')
    product_id = data.get('product_id')
    
    new_order = Order(user_id=user_id, product_id=product_id)
    db.session.add(new_order)
    db.session.commit()
    
    return jsonify({'message': 'Order created successfully', 'order_id': new_order.id}), 201

@orders_bp.route('/orders/<int:user_id>', methods=['GET'])
def get_orders(user_id):
    orders = Order.query.filter_by(user_id=user_id).all()
    return jsonify([{'order_id': order.id, 'product_id': order.product_id, 'order_date': order.order_date} for order in orders]), 200