def search_products(query, products):
    results = []
    for product in products:
        if query.lower() in product['name'].lower() or query.lower() in product['description'].lower():
            results.append(product)
    return results

def get_product_by_id(product_id, products):
    for product in products:
        if product['id'] == product_id:
            return product
    return None