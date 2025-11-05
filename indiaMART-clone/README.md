# Indian Mart Clone

This project is a clone of an Indian mart website, featuring a Python backend built with Flask and a frontend developed using HTML, CSS, and JavaScript. The application allows users to browse products, add them to a cart, and manage their orders.

## Project Structure

```
indian-mart-clone
├── backend
│   ├── app.py                # Main entry point for the backend application
│   ├── config.py             # Configuration settings for the application
│   ├── requirements.txt       # Python dependencies for the backend
│   ├── models                 # Contains data models
│   │   ├── __init__.py
│   │   ├── product.py         # Product model
│   │   ├── user.py            # User model
│   │   └── order.py           # Order model
│   ├── routes                 # Contains route definitions
│   │   ├── __init__.py
│   │   ├── auth.py            # User authentication routes
│   │   ├── products.py        # Product management routes
│   │   └── orders.py          # Order management routes
│   ├── services               # Contains business logic
│   │   ├── payment.py         # Payment processing functions
│   │   └── search.py          # Product search functions
│   ├── templates              # HTML templates for rendering views
│   │   ├── base.html
│   │   ├── products.html
│   │   └── cart.html
│   └── static                 # Static files (CSS, JS)
│       ├── css
│       │   └── backend.css
│       └── js
│           └── backend.js
├── frontend                   # Frontend application
│   ├── public
│   │   ├── index.html         # Main HTML file
│   │   ├── products.html      # Products listing page
│   │   └── cart.html          # Shopping cart page
│   ├── src
│   │   ├── css
│   │   │   └── styles.css     # Frontend styles
│   │   ├── js
│   │   │   └── main.js        # Main frontend scripts
│   │   └── components         # React components
│   │       ├── product-card.js
│   │       └── cart-widget.js
│   └── package.json           # NPM configuration file
├── tests                      # Unit tests
│   ├── test_products.py
│   └── test_auth.py
├── docker-compose.yml         # Docker configurations
├── Dockerfile                 # Dockerfile for backend
└── README.md                  # Project documentation
```

## Setup Instructions

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd indian-mart-clone
   ```

2. **Backend Setup:**
   - Navigate to the `backend` directory.
   - Install the required Python packages:
     ```
     pip install -r requirements.txt
     ```
   - Run the backend application:
     ```
     python app.py
     ```

3. **Frontend Setup:**
   - Navigate to the `frontend` directory.
   - Install the required Node.js packages:
     ```
     npm install
     ```
   - Start the frontend application:
     ```
     npm start
     ```

## Usage

- Access the frontend application in your web browser at `http://localhost:3000`.
- Use the backend API for product management and order processing.

## Contributing

Feel free to submit issues or pull requests for improvements and features.