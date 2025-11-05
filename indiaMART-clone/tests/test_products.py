import unittest
from backend.app import app
from backend.models.product import Product

class ProductTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_product_creation(self):
        product_data = {
            'name': 'Test Product',
            'price': 100.0,
            'description': 'This is a test product.'
        }
        response = self.app.post('/api/products', json=product_data)
        self.assertEqual(response.status_code, 201)
        self.assertIn('Test Product', response.get_data(as_text=True))

    def test_get_products(self):
        response = self.app.get('/api/products')
        self.assertEqual(response.status_code, 200)
        self.assertIsInstance(response.json, list)

    def test_product_details(self):
        product = Product(name='Sample Product', price=50.0, description='Sample description')
        product.save()
        response = self.app.get(f'/api/products/{product.id}')
        self.assertEqual(response.status_code, 200)
        self.assertIn('Sample Product', response.get_data(as_text=True))

if __name__ == '__main__':
    unittest.main()