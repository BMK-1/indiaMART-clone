from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from routes import auth, products, orders

app = Flask(__name__)
CORS(app)

# Load configuration
app.config.from_object('config.Config')

# Initialize database
db = SQLAlchemy(app)

# Register blueprints
app.register_blueprint(auth.bp)
app.register_blueprint(products.bp)
app.register_blueprint(orders.bp)

@app.route('/')
def home():
    return "Welcome to Indian Mart Clone!"

if __name__ == '__main__':
    app.run(debug=True)