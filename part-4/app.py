"""
Part 4: Dynamic Routes - URL Parameters
========================================
How to Run:
1. Make sure venv is activated
2. Run: python app.py
3. Try different URLs like /user/YourName or /post/123
"""

from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/user/<username>')  # <username> captures any text from URL, visit: /user/Alice, /user/Bob
def user_profile(username):
    return render_template('user.html', username=username)


@app.route('/post/<int:post_id>')  # <int:post_id> captures only integers, /post/abc returns 404
def show_post(post_id):
    posts = {  # Simulated post data (in real apps, this comes from a database)
        1: {'title': 'Getting Started with Flask', 'content': 'Flask is a micro-framework...'},
        2: {'title': 'Understanding Routes', 'content': 'Routes map URLs to functions...'},
        3: {'title': 'Working with Templates', 'content': 'Jinja2 makes HTML dynamic...'},
    }
    post = posts.get(post_id)  # Get the post or None if not found
    return render_template('post.html', post_id=post_id, post=post)


@app.route('/user/<username>/post/<int:post_id>')  # Multiple dynamic segments, visit: /user/Alice/post/1
def user_post(username, post_id):
    return render_template('user_post.html', username=username, post_id=post_id)


@app.route('/about/')  # Trailing slash means both /about and /about/ work
def about():
    return render_template('about.html')


@app.route('/links')  # Demonstrates url_for() - generates URLs dynamically (better than hardcoding!)
def show_links():
    links = {
        'home': url_for('home'),
        'about': url_for('about'),
        'user_alice': url_for('user_profile', username='Alice'),
        'user_bob': url_for('user_profile', username='Bob'),
        'post_1': url_for('show_post', post_id=1),
        'post_2': url_for('show_post', post_id=2),
        'prod_1': url_for('show_product', prod_id=1),
        'prod_2': url_for('show_product', prod_id=2),
        'prod_3': url_for('show_product', prod_id=3),
        'cat_ele':url_for('category_product', category_name='electronics', product_id=1),
        'cat_acc': url_for(
    'category_product',
    category_name='accessories',
    product_id=3
)
    }
    return render_template('links.html', links=links)

@app.route('/product/<int:prod_id>')
def show_product(prod_id):
    products = {   # Simulated product data
        1: {'name': 'TV', 'price': 'Rs. 20,000'},
        2: {'name': 'Laptop', 'price': 'Rs. 45,000'},
        3: {'name': 'RAM', 'price': 'Rs. 15,000'}
    }

    prod = products.get(prod_id)  # get product or None

    return render_template('product.html', product=prod, prod_id=prod_id)

# 4.2
@app.route('/category/<category_name>/product/<int:product_id>')
def category_product(category_name, product_id):

    products = {
        'electronics': {
            1: {'name': 'TV', 'price': 'Rs. 20,000'},
            2: {'name': 'Laptop', 'price': 'Rs. 45,000'}
        },
        'accessories': {
            3: {'name': 'RAM', 'price': 'Rs. 15,000'},
            4: {'name': 'Mouse', 'price': 'Rs. 800'}
        }
    }

    category = products.get(category_name)
    product = None

    if category:
        product = category.get(product_id)

    return render_template(
        'category_product.html',
        category_name=category_name,
        product=product,
        product_id=product_id
    )

#4.3
@app.route('/search/<query>')
def search(query):
    return render_template('search.html', query=query)

@app.route('/search', methods=['GET', 'POST'])
def search_form():
    if request.method == 'POST':
        query = request.form.get('query')
        return redirect(url_for('search', query=query))
    return render_template('search.html')


if __name__ == '__main__':
    app.run(debug=True)


# =============================================================================
# URL PARAMETER TYPES:
# =============================================================================
#
# <variable>         - String (default), accepts any text without slashes
# <int:variable>     - Integer, accepts only positive integers
# <float:variable>   - Float, accepts floating point numbers
# <path:variable>    - String, but also accepts slashes
# <uuid:variable>    - UUID strings
#
# =============================================================================

# =============================================================================
# EXERCISES:
# =============================================================================
#
# Exercise 4.1: Create a product page
#   - Add route /product/<int:product_id>
#   - Create a products dictionary with id, name, price
#   - Display product details or "Not Found" message
#
# Exercise 4.2: Category and product route
#   - Add route /category/<category_name>/product/<int:product_id>
#   - Display both the category and product information
#
# Exercise 4.3: Search route
#   - Add route /search/<query>
#   - Display "Search results for: [query]"
#   - Bonus: Add a simple search form that redirects to this route
#
# =============================================================================
