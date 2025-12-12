from flask import Flask, render_template_string, request, session, redirect, url_for, jsonify
import secrets
import os

app = Flask(__name__, static_folder='static', static_url_path='/static')
app.secret_key = secrets.token_hex(16)

# Sample products data
PRODUCTS = [
    {"id": 1, "name": "Wireless Headphones", "price": 6599, "image": "🎧", "category": "Electronics"},
    {"id": 2, "name": "Smart Watch", "price": 16499, "image": "⌚", "category": "Electronics"},
    {"id": 3, "name": "Laptop Backpack", "price": 4119, "image": "🎒", "category": "Accessories"},
    {"id": 4, "name": "Coffee Maker", "price": 7419, "image": "☕", "category": "Home"},
    {"id": 5, "name": "Yoga Mat", "price": 2469, "image": "🧘", "category": "Sports"},
    {"id": 6, "name": "Book Collection", "price": 3299, "image": "📚", "category": "Books"},
    {"id": 7, "name": "Sunglasses", "price": 10719, "image": "🕶️", "category": "Accessories"},
    {"id": 8, "name": "Running Shoes", "price": 9889, "image": "👟", "category": "Sports"},
    {"id": 9, "name": "Desk Lamp", "price": 3789, "image": "💡", "category": "Home"},
    {"id": 10, "name": "Water Bottle", "price": 2059, "image": "🍶", "category": "Sports"},
    {"id": 11, "name": "Bluetooth Speaker", "price": 5769, "image": "🔊", "category": "Electronics"},
    {"id": 12, "name": "Plant Pot", "price": 1649, "image": "🪴", "category": "Home"},
    {"id": 13, "name": "Camera", "price": 37099, "image": "📷", "category": "Electronics"},
    {"id": 14, "name": "Notebook Set", "price": 1319, "image": "📓", "category": "Stationery"},
    {"id": 15, "name": "Travel Mug", "price": 1899, "image": "🥤", "category": "Accessories"},
    {"id": 16, "name": "Gaming Mouse", "price": 4949, "image": "🖱️", "category": "Electronics"},
    {"id": 17, "name": "Wall Clock", "price": 2889, "image": "🕐", "category": "Home"},
    {"id": 18, "name": "Fitness Band", "price": 7419, "image": "📱", "category": "Sports"},
    {"id": 19, "name": "Candle Set", "price": 2309, "image": "🕯️", "category": "Home"},
    {"id": 20, "name": "Keyboard", "price": 8239, "image": "⌨️", "category": "Electronics"},
    {"id": 21, "name": "Phone Case", "price": 1649, "image": "📱", "category": "Accessories"},
    {"id": 22, "name": "Leather Wallet", "price": 3789, "image": "👛", "category": "Accessories"},
    {"id": 23, "name": "USB Cable", "price": 1069, "image": "🔌", "category": "Electronics"},
    {"id": 24, "name": "Desk Organizer", "price": 2469, "image": "📦", "category": "Stationery"},
    {"id": 25, "name": "Power Bank", "price": 3299, "image": "🔋", "category": "Electronics"},
    {"id": 26, "name": "Screen Protector", "price": 1239, "image": "📲", "category": "Accessories"},
    {"id": 27, "name": "Car Phone Holder", "price": 2059, "image": "🚗", "category": "Accessories"},
    {"id": 28, "name": "Laptop Stand", "price": 4539, "image": "💻", "category": "Accessories"},
    {"id": 29, "name": "Wireless Charger", "price": 2889, "image": "⚡", "category": "Electronics"},
    {"id": 30, "name": "Willow Cricket Bat", "price": 2969, "image": "🏏", "category": "Sports"},
]

HOME_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ShopHub - Your Premium Shopping Destination</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        html {
            scroll-behavior: smooth;
            overflow-x: hidden;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-image: url('/static/home-bg.jpg');
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
            background-repeat: no-repeat;
            background-color: #667eea;
            min-height: 100vh;
            overflow-x: hidden;
            position: relative;
            -webkit-font-smoothing: antialiased;
            -moz-osx-font-smoothing: grayscale;
        }
        
        body::before {
            content: '';
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(102, 126, 234, 0.15);
            z-index: -1;
        }
        
        nav {
            background: rgba(255, 255, 255, 0.85);
            backdrop-filter: blur(20px);
            padding: 1.2rem 5%;
            position: fixed;
            width: 100%;
            top: 0;
            z-index: 1000;
            box-shadow: 0 4px 30px rgba(0,0,0,0.2);
            animation: slideDown 0.5s ease;
            border-bottom: 1px solid rgba(255, 255, 255, 0.3);
            will-change: transform;
            transform: translateZ(0);
        }
        
        @keyframes slideDown {
            from { transform: translateY(-100%); }
            to { transform: translateY(0); }
        }
        
        nav .container {
            display: flex;
            justify-content: space-between;
            align-items: center;
            max-width: 1200px;
            margin: 0 auto;
        }
        
        .logo {
            font-size: 2rem;
            font-weight: 800;
            background: linear-gradient(135deg, #667eea, #764ba2);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            cursor: pointer;
            text-shadow: 0 2px 10px rgba(0,0,0,0.1);
            letter-spacing: 0.5px;
        }
        
        .nav-right {
            display: flex;
            align-items: center;
            gap: 1rem;
        }
        
        .nav-links {
            display: flex;
            gap: 0.5rem;
            list-style: none;
            background: rgba(255, 255, 255, 0.6);
            padding: 0.6rem 1.2rem;
            border-radius: 30px;
            backdrop-filter: blur(15px);
            border: 1px solid rgba(102, 126, 234, 0.3);
            box-shadow: 0 2px 15px rgba(0,0,0,0.1);
        }
        
        .nav-links a {
            text-decoration: none;
            color: #333;
            font-weight: 600;
            transition: all 0.2s ease;
            position: relative;
            padding: 0.6rem 1.2rem;
            border-radius: 25px;
            font-size: 1rem;
        }
        
        .nav-links a:hover {
            color: #667eea;
            background: rgba(102, 126, 234, 0.2);
            transform: translateY(-2px);
        }
        
        .cart-btn {
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            padding: 0.9rem 2rem;
            border-radius: 30px;
            text-decoration: none;
            font-weight: 700;
            font-size: 1.05rem;
            transition: all 0.2s ease;
            box-shadow: 0 6px 25px rgba(102, 126, 234, 0.6);
            position: relative;
            border: 2px solid rgba(255, 255, 255, 0.4);
            will-change: transform;
        }
        
        .cart-btn:hover {
            transform: translateY(-4px);
            box-shadow: 0 8px 30px rgba(102, 126, 234, 0.7);
            background: linear-gradient(135deg, #764ba2, #667eea);
        }
        
        .cart-count {
            position: absolute;
            top: -10px;
            right: -10px;
            background: #ff6b6b;
            color: white;
            border-radius: 50%;
            width: 26px;
            height: 26px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 0.85rem;
            font-weight: bold;
            border: 2px solid white;
            box-shadow: 0 2px 8px rgba(0,0,0,0.2);
        }
        
        .hero {
            margin-top: 80px;
            padding: 6rem 5% 4rem;
            text-align: center;
            color: white;
            animation: fadeInUp 1s ease;
        }
        
        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(30px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .hero h1 {
            font-size: 4.5rem;
            margin-bottom: 1.5rem;
            text-shadow: 0 8px 30px rgba(0,0,0,0.5);
            font-weight: 900;
            letter-spacing: 1px;
        }
        
        .hero p {
            font-size: 1.8rem;
            margin-bottom: 3rem;
            opacity: 0.98;
            text-shadow: 0 4px 15px rgba(0,0,0,0.4);
            font-weight: 500;
        }
        
        .cta-button {
            background: white;
            color: #667eea;
            padding: 1.3rem 4rem;
            border-radius: 40px;
            text-decoration: none;
            font-weight: 800;
            font-size: 1.3rem;
            display: inline-block;
            transition: all 0.2s ease;
            box-shadow: 0 12px 40px rgba(0,0,0,0.4);
            border: 3px solid rgba(255, 255, 255, 0.6);
            will-change: transform;
        }
        
        .cta-button:hover {
            transform: translateY(-6px) scale(1.05);
            box-shadow: 0 15px 45px rgba(0,0,0,0.4);
            background: linear-gradient(135deg, #ffffff, #f0f0f0);
        }
        
        section {
            padding: 4rem 5%;
            background: rgba(255, 255, 255, 0.75);
            backdrop-filter: blur(15px);
        }
        
        section:nth-child(even) {
            background: rgba(248, 249, 250, 0.75);
            backdrop-filter: blur(15px);
        }
        
        .section-container {
            max-width: 1200px;
            margin: 0 auto;
        }
        
        h2 {
            font-size: 2.8rem;
            text-align: center;
            margin-bottom: 3rem;
            color: #333;
            position: relative;
            display: inline-block;
            left: 50%;
            transform: translateX(-50%);
            font-weight: 800;
        }
        
        h2::after {
            content: '';
            position: absolute;
            bottom: -10px;
            left: 50%;
            transform: translateX(-50%);
            width: 60px;
            height: 4px;
            background: linear-gradient(135deg, #667eea, #764ba2);
            border-radius: 2px;
        }
        
        .about-content {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 2rem;
            animation: fadeIn 1s ease;
        }
        
        @keyframes fadeIn {
            from { opacity: 0; }
            to { opacity: 1; }
        }
        
        .about-card {
            background: rgba(255, 255, 255, 0.85);
            backdrop-filter: blur(10px);
            padding: 2.5rem;
            border-radius: 20px;
            box-shadow: 0 8px 30px rgba(0,0,0,0.15);
            transition: all 0.2s ease;
            border: 2px solid rgba(255, 255, 255, 0.5);
            will-change: transform;
        }
        
        .about-card:hover {
            transform: translateY(-10px);
            box-shadow: 0 15px 40px rgba(102, 126, 234, 0.3);
            border-color: #667eea;
            background: rgba(255, 255, 255, 0.95);
        }
        
        .about-card h3 {
            font-size: 1.4rem;
            font-weight: 700;
        }
        
        .about-card p {
            font-size: 1.05rem;
            line-height: 1.6;
        }
        
        .services-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 2rem;
        }
        
        .service-card {
            background: rgba(255, 255, 255, 0.85);
            backdrop-filter: blur(10px);
            padding: 3rem;
            border-radius: 20px;
            text-align: center;
            box-shadow: 0 8px 30px rgba(0,0,0,0.15);
            transition: all 0.2s ease;
            border: 2px solid rgba(255, 255, 255, 0.5);
            will-change: transform;
        }
        
        .service-card:hover {
            transform: translateY(-10px);
            border-color: #667eea;
            box-shadow: 0 15px 40px rgba(102, 126, 234, 0.35);
            background: rgba(255, 255, 255, 0.95);
        }
        
        .service-icon {
            font-size: 3.5rem;
            margin-bottom: 1.5rem;
        }
        
        .service-card h3 {
            color: #333;
            margin-bottom: 1rem;
            font-size: 1.4rem;
            font-weight: 700;
        }
        
        .service-card p {
            font-size: 1.05rem;
            line-height: 1.6;
        }
        
        .contact-form {
            max-width: 600px;
            margin: 0 auto;
            background: rgba(255, 255, 255, 0.85);
            backdrop-filter: blur(10px);
            padding: 3rem;
            border-radius: 20px;
            box-shadow: 0 8px 30px rgba(0,0,0,0.15);
            border: 2px solid rgba(255, 255, 255, 0.5);
        }
        
        .form-group {
            margin-bottom: 1.8rem;
        }
        
        .form-group label {
            display: block;
            margin-bottom: 0.7rem;
            color: #333;
            font-weight: 700;
            font-size: 1.05rem;
        }
        
        .form-group input,
        .form-group textarea {
            width: 100%;
            padding: 1rem;
            border: 2px solid rgba(102, 126, 234, 0.3);
            border-radius: 12px;
            font-size: 1.05rem;
            transition: all 0.2s ease;
            background: rgba(255, 255, 255, 0.9);
        }
        
        .form-group input:focus,
        .form-group textarea:focus {
            outline: none;
            border-color: #667eea;
            box-shadow: 0 0 15px rgba(102, 126, 234, 0.3);
            background: white;
        }
        
        .submit-btn {
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            padding: 1.2rem 2.5rem;
            border: none;
            border-radius: 35px;
            font-size: 1.2rem;
            font-weight: 800;
            cursor: pointer;
            width: 100%;
            transition: all 0.2s ease;
            box-shadow: 0 8px 25px rgba(102, 126, 234, 0.5);
            will-change: transform;
        }
        
        .submit-btn:hover {
            transform: translateY(-4px);
            box-shadow: 0 12px 35px rgba(102, 126, 234, 0.7);
        }
        
        footer {
            background: rgba(26, 26, 26, 0.9);
            color: white;
            text-align: center;
            padding: 2.5rem;
            backdrop-filter: blur(15px);
            font-size: 1.05rem;
        }
        
        .floating-elements {
            position: fixed;
            width: 100%;
            height: 100%;
            top: 0;
            left: 0;
            pointer-events: none;
            z-index: 0;
        }
        
        .floating-circle {
            position: absolute;
            border-radius: 50%;
            background: rgba(255, 255, 255, 0.15);
            animation: float 6s ease-in-out infinite;
        }
        
        @keyframes float {
            0%, 100% { transform: translateY(0) rotate(0deg); }
            50% { transform: translateY(-30px) rotate(180deg); }
        }
        
        .circle1 { width: 80px; height: 80px; top: 10%; left: 10%; animation-delay: 0s; }
        .circle2 { width: 120px; height: 120px; top: 60%; right: 10%; animation-delay: 2s; }
        .circle3 { width: 100px; height: 100px; bottom: 20%; left: 50%; animation-delay: 4s; }
    </style>
</head>
<body>
    <div class="floating-elements">
        <div class="floating-circle circle1"></div>
        <div class="floating-circle circle2"></div>
        <div class="floating-circle circle3"></div>
    </div>
    
    <nav>
        <div class="container">
            <div class="logo">🛍️ ShopHub</div>
            <div class="nav-right">
                <ul class="nav-links">
                    <li><a href="#home">Home</a></li>
                    <li><a href="#about">About</a></li>
                    <li><a href="#services">Services</a></li>
                    <li><a href="#contact">Contact</a></li>
                </ul>
                <a href="/shop" class="cart-btn">
                    Start Shopping 🛒
                    {% if cart_count > 0 %}
                    <span class="cart-count">{{ cart_count }}</span>
                    {% endif %}
                </a>
            </div>
        </div>
    </nav>
    
    <div class="hero" id="home">
        <h1>Welcome to ShopHub</h1>
        <p>Your Premium Shopping Destination</p>
        <a href="/shop" class="cta-button">Explore Products</a>
    </div>
    
    <section id="about">
        <div class="section-container">
            <h2>About Us</h2>
            <div class="about-content">
                <div class="about-card">
                    <h3>🎯 Our Mission</h3>
                    <br>
                    <p>To provide high-quality products at affordable prices, making premium shopping accessible to everyone.</p>
                </div>
                <div class="about-card">
                    <h3>⭐ Our Vision</h3>
                    <br>
                    <p>To become the most trusted and customer-centric e-commerce platform, setting new standards in online retail.</p>
                </div>
                <div class="about-card">
                    <h3>💎 Our Values</h3>
                    <br>
                    <p>Quality, integrity, customer satisfaction, and innovation drive everything we do at ShopHub.</p>
                </div>
            </div>
        </div>
    </section>
    
    <section id="services">
        <div class="section-container">
            <h2>Our Services</h2>
            <div class="services-grid">
                <div class="service-card">
                    <div class="service-icon">🚚</div>
                    <h3>Free Shipping</h3>
                    <p>Free delivery on all orders above ₹4,000</p>
                </div>
                <div class="service-card">
                    <div class="service-icon">🔒</div>
                    <h3>Secure Payment</h3>
                    <p>100% secure payment processing</p>
                </div>
                <div class="service-card">
                    <div class="service-icon">↩️</div>
                    <h3>Easy Returns</h3>
                    <p>30-day hassle-free return policy</p>
                </div>
                <div class="service-card">
                    <div class="service-icon">💬</div>
                    <h3>24/7 Support</h3>
                    <p>Round-the-clock customer assistance</p>
                </div>
            </div>
        </div>
    </section>
    
    <section id="contact">
        <div class="section-container">
            <h2>Contact Us</h2>
            <form class="contact-form" onsubmit="handleSubmit(event)">
                <div class="form-group">
                    <label for="name">Name</label>
                    <input type="text" id="name" name="name" required>
                </div>
                <div class="form-group">
                    <label for="email">Email</label>
                    <input type="email" id="email" name="email" required>
                </div>
                <div class="form-group">
                    <label for="message">Message</label>
                    <textarea id="message" name="message" rows="5" required></textarea>
                </div>
                <button type="submit" class="submit-btn">Send Message</button>
            </form>
        </div>
    </section>
    
    <footer>
        <p>&copy; 2025 ShopHub. All rights reserved. Made with ❤️</p>
    </footer>
    
    <script>
        function handleSubmit(e) {
            e.preventDefault();
            alert('Thank you for your message! We will get back to you soon.');
            e.target.reset();
        }
        
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', function (e) {
                e.preventDefault();
                const target = document.querySelector(this.getAttribute('href'));
                if (target) {
                    target.scrollIntoView({ behavior: 'smooth', block: 'start' });
                }
            });
        });
    </script>
</body>
</html>
"""

SHOP_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Shop - ShopHub</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        html {
            scroll-behavior: smooth;
            overflow-x: hidden;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-image: url('/static/shop-bg.jpg');
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
            background-repeat: no-repeat;
            background-color: #c3cfe2;
            min-height: 100vh;
            position: relative;
            -webkit-font-smoothing: antialiased;
            -moz-osx-font-smoothing: grayscale;
            overflow-x: hidden;
        }
        
        body::before {
            content: '';
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(195, 207, 226, 0.15);
            z-index: -1;
        }
        
        nav {
            background: rgba(255, 255, 255, 0.98);
            backdrop-filter: blur(15px);
            padding: 1rem 5%;
            position: fixed;
            width: 100%;
            top: 0;
            z-index: 1000;
            box-shadow: 0 4px 30px rgba(0,0,0,0.15);
            will-change: transform;
            transform: translateZ(0);
        }
        
        nav .container {
            display: flex;
            justify-content: space-between;
            align-items: center;
            max-width: 1200px;
            margin: 0 auto;
        }
        
        .logo {
            font-size: 2rem;
            font-weight: 800;
            background: linear-gradient(135deg, #667eea, #764ba2);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            letter-spacing: 0.5px;
        }
        
        .nav-right {
            display: flex;
            align-items: center;
            gap: 1rem;
        }
        
        .nav-links {
            display: flex;
            gap: 0.5rem;
            align-items: center;
            background: linear-gradient(135deg, rgba(102, 126, 234, 0.15), rgba(118, 75, 162, 0.15));
            padding: 0.5rem 1rem;
            border-radius: 25px;
            backdrop-filter: blur(10px);
            border: 1px solid rgba(102, 126, 234, 0.3);
        }
        
        .nav-links a {
            text-decoration: none;
            color: #333;
            font-weight: 600;
            transition: all 0.2s ease;
            padding: 0.5rem 1rem;
            border-radius: 20px;
        }
        
        .nav-links a:hover {
            color: #667eea;
            background: rgba(102, 126, 234, 0.2);
        }
        
        .cart-btn {
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            padding: 0.8rem 1.8rem;
            border-radius: 30px;
            text-decoration: none;
            font-weight: 700;
            transition: all 0.3s ease;
            position: relative;
            box-shadow: 0 6px 20px rgba(102, 126, 234, 0.5);
            border: 2px solid rgba(255, 255, 255, 0.3);
        }
        
        .cart-btn:hover {
            transform: translateY(-4px);
            box-shadow: 0 8px 30px rgba(102, 126, 234, 0.7);
            background: linear-gradient(135deg, #764ba2, #667eea);
        }
        
        .cart-count {
            position: absolute;
            top: -10px;
            right: -10px;
            background: #ff6b6b;
            color: white;
            border-radius: 50%;
            width: 26px;
            height: 26px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 0.85rem;
            font-weight: bold;
            border: 2px solid white;
            box-shadow: 0 2px 8px rgba(0,0,0,0.2);
        }
        
        .shop-container {
            max-width: 1200px;
            margin: 100px auto 2rem;
            padding: 0 5%;
        }
        
        h1 {
            text-align: center;
            color: #333;
            margin-bottom: 3rem;
            font-size: 3rem;
            font-weight: 900;
            text-shadow: 0 3px 10px rgba(255,255,255,0.8);
            background: rgba(255, 255, 255, 0.85);
            backdrop-filter: blur(10px);
            padding: 2rem;
            border-radius: 25px;
            box-shadow: 0 8px 30px rgba(0,0,0,0.2);
            border: 2px solid rgba(255, 255, 255, 0.5);
        }
        
        .products-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
            gap: 2rem;
        }
        
        .product-card {
            background: rgba(255, 255, 255, 0.9);
            backdrop-filter: blur(15px);
            border-radius: 20px;
            padding: 2rem;
            box-shadow: 0 8px 30px rgba(0,0,0,0.2);
            transition: all 0.2s ease;
            animation: fadeIn 0.5s ease;
            border: 2px solid rgba(255, 255, 255, 0.5);
            will-change: transform;
        }
        
        @keyframes fadeIn {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .product-card:hover {
            transform: translateY(-12px);
            box-shadow: 0 15px 50px rgba(102, 126, 234, 0.4);
            border-color: #667eea;
            background: rgba(255, 255, 255, 0.95);
        }
        
        .product-image {
            font-size: 4.5rem;
            text-align: center;
            margin-bottom: 1.5rem;
        }
        
        .product-name {
            font-size: 1.3rem;
            font-weight: 700;
            color: #333;
            margin-bottom: 0.7rem;
        }
        
        .product-category {
            color: #667eea;
            font-size: 1rem;
            margin-bottom: 0.7rem;
            font-weight: 700;
        }
        
        .product-price {
            font-size: 1.7rem;
            color: #764ba2;
            font-weight: 900;
            margin-bottom: 1.2rem;
        }
        
        .add-to-cart-btn {
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            border: none;
            padding: 1rem;
            border-radius: 15px;
            width: 100%;
            cursor: pointer;
            font-weight: 800;
            font-size: 1.1rem;
            transition: all 0.2s ease;
            box-shadow: 0 6px 20px rgba(102, 126, 234, 0.5);
            will-change: transform;
        }
        
        .add-to-cart-btn:hover {
            transform: scale(1.05);
            box-shadow: 0 8px 30px rgba(102, 126, 234, 0.7);
            background: linear-gradient(135deg, #764ba2, #667eea);
        }
        
        .notification {
            position: fixed;
            top: 100px;
            right: 20px;
            background: #4caf50;
            color: white;
            padding: 1.2rem 2.5rem;
            border-radius: 15px;
            box-shadow: 0 8px 30px rgba(0,0,0,0.3);
            animation: slideIn 0.3s ease;
            z-index: 1001;
            font-weight: 700;
            font-size: 1.1rem;
        }
        
        @keyframes slideIn {
            from {
                transform: translateX(400px);
                opacity: 0;
            }
            to {
                transform: translateX(0);
                opacity: 1;
            }
        }
    </style>
</head>
<body>
    <nav>
        <div class="container">
            <div class="logo">🛍️ ShopHub</div>
            <div class="nav-right">
                <div class="nav-links">
                    <a href="/">Home</a>
                    <a href="/shop">Shop</a>
                </div>
                <a href="/checkout" class="cart-btn">
                    Cart ({{ cart_count }})
                    {% if cart_count > 0 %}
                    <span class="cart-count">{{ cart_count }}</span>
                    {% endif %}
                </a>
            </div>
        </div>
    </nav>
    
    <div class="shop-container">
        <h1>🛒 Our Products</h1>
        <div class="products-grid">
            {% for product in products %}
            <div class="product-card">
                <div class="product-image">{{ product.image }}</div>
                <div class="product-name">{{ product.name }}</div>
                <div class="product-category">{{ product.category }}</div>
                <div class="product-price">₹{{ '%0.0f'|format(product.price)|replace('.0', '') }}</div>
                <button class="add-to-cart-btn" onclick="addToCart({{ product.id }})">
                    Add to Cart
                </button>
            </div>
            {% endfor %}
        </div>
    </div>
    
    <script>
        function addToCart(productId) {
            fetch('/add_to_cart', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ product_id: productId })
            })
            .then(response => response.json())
            .then(data => {
                showNotification('Product added to cart!');
                updateCartCount(data.cart_count);
            });
        }
        
        function showNotification(message) {
            const notif = document.createElement('div');
            notif.className = 'notification';
            notif.textContent = message;
            document.body.appendChild(notif);
            
            setTimeout(() => {
                notif.remove();
            }, 2000);
        }
        
        function updateCartCount(count) {
            const cartBtn = document.querySelector('.cart-btn');
            const countMatch = cartBtn.textContent.match(/Cart \((\d+)\)/);
            if (countMatch) {
                cartBtn.innerHTML = cartBtn.innerHTML.replace(/Cart \(\d+\)/, `Cart (${count})`);
            }
            
            const cartCountBadge = document.querySelector('.cart-count');
            if (cartCountBadge) {
                cartCountBadge.textContent = count;
            } else if (count > 0) {
                const badge = document.createElement('span');
                badge.className = 'cart-count';
                badge.textContent = count;
                cartBtn.appendChild(badge);
            }
        }
    </script>
</body>
</html>
"""

CHECKOUT_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Checkout - ShopHub</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        html {
            scroll-behavior: smooth;
            overflow-x: hidden;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
            min-height: 100vh;
            -webkit-font-smoothing: antialiased;
            -moz-osx-font-smoothing: grayscale;
        }
        
        nav {
            background: rgba(255, 255, 255, 0.85);
            backdrop-filter: blur(20px);
            padding: 1.2rem 5%;
            box-shadow: 0 4px 30px rgba(0,0,0,0.2);
            border-bottom: 1px solid rgba(255, 255, 255, 0.3);
            will-change: transform;
            transform: translateZ(0);
        }
        
        nav .container {
            display: flex;
            justify-content: space-between;
            align-items: center;
            max-width: 1200px;
            margin: 0 auto;
        }
        
        .logo {
            font-size: 1.8rem;
            font-weight: bold;
            background: linear-gradient(135deg, #667eea, #764ba2);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        
        .nav-right {
            display: flex;
            align-items: center;
            gap: 1rem;
        }
        
        .nav-links {
            display: flex;
            gap: 0.5rem;
            background: rgba(255, 255, 255, 0.6);
            padding: 0.5rem 1rem;
            border-radius: 25px;
            backdrop-filter: blur(10px);
            border: 1px solid rgba(102, 126, 234, 0.2);
        }
        
        .nav-links a {
            text-decoration: none;
            color: #333;
            font-weight: 600;
            margin-left: 2rem;
            font-size: 1rem;
            transition: all 0.3s ease;
        }
        
        .nav-links a:hover {
            color: #667eea;
        }
        
        .checkout-container {
            max-width: 900px;
            margin: 2rem auto;
            padding: 0 5%;
        }
        
        h1 {
            text-align: center;
            color: white;
            margin-bottom: 2rem;
            font-size: 3rem;
            font-weight: 900;
            text-shadow: 0 4px 20px rgba(0,0,0,0.3);
        }
        
        .cart-items {
            background: rgba(255, 255, 255, 0.9);
            backdrop-filter: blur(15px);
            border-radius: 20px;
            padding: 2.5rem;
            margin-bottom: 2rem;
            box-shadow: 0 8px 30px rgba(0,0,0,0.2);
            border: 2px solid rgba(255, 255, 255, 0.5);
        }
        
        .cart-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 1.5rem;
            border-bottom: 1px solid rgba(102, 126, 234, 0.2);
            animation: fadeIn 0.5s ease;
        }
        
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .cart-item:last-child {
            border-bottom: none;
        }
        
        .item-info {
            display: flex;
            align-items: center;
            gap: 1rem;
        }
        
        .item-icon {
            font-size: 2.5rem;
        }
        
        .item-details h3 {
            color: #333;
            margin-bottom: 0.5rem;
            font-size: 1.3rem;
            font-weight: 700;
        }
        
        .item-price {
            color: #764ba2;
            font-weight: bold;
            font-size: 1.2rem;
        }
        
        .item-actions {
            display: flex;
            align-items: center;
            gap: 1rem;
        }
        
        .quantity-control {
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }
        
        .qty-btn {
            background: #667eea;
            color: white;
            border: none;
            width: 35px;
            height: 35px;
            border-radius: 8px;
            cursor: pointer;
            font-size: 1.3rem;
            font-weight: bold;
            transition: all 0.2s ease;
            will-change: transform;
        }
        
        .qty-btn:hover {
            background: #764ba2;
            transform: scale(1.15);
        }
        
        .quantity {
            font-weight: bold;
            min-width: 35px;
            text-align: center;
            font-size: 1.2rem;
        }
        
        .remove-btn {
            background: #ff6b6b;
            color: white;
            border: none;
            padding: 0.7rem 1.3rem;
            border-radius: 8px;
            cursor: pointer;
            transition: all 0.2s ease;
            font-weight: 700;
            font-size: 1rem;
            will-change: transform;
        }
        
        .remove-btn:hover {
            background: #ff5252;
            transform: scale(1.08);
        }
        
        .summary {
            background: rgba(255, 255, 255, 0.9);
            backdrop-filter: blur(15px);
            border-radius: 20px;
            padding: 2.5rem;
            box-shadow: 0 8px 30px rgba(0,0,0,0.2);
            border: 2px solid rgba(255, 255, 255, 0.5);
        }
        
        .summary h2 {
            margin-bottom: 1.5rem;
            color: #333;
            font-size: 1.8rem;
            font-weight: 800;
        }
        
        .summary-row {
            display: flex;
            justify-content: space-between;
            margin-bottom: 1rem;
            padding-bottom: 1rem;
            border-bottom: 1px solid rgba(102, 126, 234, 0.2);
            font-size: 1.1rem;
        }
        
        .summary-row:last-child {
            border-bottom: none;
            font-size: 1.5rem;
            font-weight: bold;
            color: #764ba2;
        }
        
        .billing-form {
            background: rgba(255, 255, 255, 0.9);
            backdrop-filter: blur(15px);
            border-radius: 20px;
            padding: 2.5rem;
            margin-top: 2rem;
            box-shadow: 0 8px 30px rgba(0,0,0,0.2);
            border: 2px solid rgba(255, 255, 255, 0.5);
        }
        
        .form-group {
            margin-bottom: 1.5rem;
        }
        
        .form-group label {
            display: block;
            margin-bottom: 0.7rem;
            color: #333;
            font-weight: 700;
            font-size: 1.05rem;
        }
        
        .form-group input {
            width: 100%;
            padding: 1rem;
            border: 2px solid rgba(102, 126, 234, 0.3);
            border-radius: 12px;
            font-size: 1.05rem;
            transition: all 0.2s ease;
            background: rgba(255, 255, 255, 0.9);
        }
        
        .form-group input:focus {
            outline: none;
            border-color: #667eea;
            box-shadow: 0 0 15px rgba(102, 126, 234, 0.3);
            background: white;
        }
        
        .form-row {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 1rem;
        }
        
        .checkout-btn {
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            border: none;
            padding: 1.2rem 2.5rem;
            border-radius: 35px;
            font-size: 1.3rem;
            font-weight: 800;
            cursor: pointer;
            width: 100%;
            margin-top: 1rem;
            transition: all 0.2s ease;
            box-shadow: 0 8px 25px rgba(102, 126, 234, 0.5);
            will-change: transform;
        }
        
        .checkout-btn:hover {
            transform: translateY(-4px);
            box-shadow: 0 12px 35px rgba(102, 126, 234, 0.7);
        }
        
        .empty-cart {
            text-align: center;
            padding: 4rem;
            background: rgba(255, 255, 255, 0.9);
            backdrop-filter: blur(15px);
            border-radius: 20px;
            box-shadow: 0 8px 30px rgba(0,0,0,0.2);
            border: 2px solid rgba(255, 255, 255, 0.5);
        }
        
        .empty-cart-icon {
            font-size: 6rem;
            margin-bottom: 1.5rem;
        }
        
        .empty-cart h2 {
            font-size: 2rem;
            font-weight: 800;
            color: #333;
        }
        
        .empty-cart p {
            font-size: 1.1rem;
            color: #666;
        }
        
        .shop-link {
            display: inline-block;
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            padding: 1.2rem 2.5rem;
            border-radius: 35px;
            text-decoration: none;
            margin-top: 1.5rem;
            transition: all 0.2s ease;
            font-weight: 800;
            font-size: 1.2rem;
            box-shadow: 0 8px 25px rgba(102, 126, 234, 0.5);
            will-change: transform;
        }
        
        .shop-link:hover {
            transform: translateY(-4px);
            box-shadow: 0 12px 35px rgba(102, 126, 234, 0.7);
        }
        
        .success-message {
            background: linear-gradient(135deg, #4caf50, #45a049);
            color: white;
            padding: 1.8rem;
            border-radius: 15px;
            text-align: center;
            margin-bottom: 2rem;
            animation: slideDown 0.5s ease;
            font-weight: 700;
            font-size: 1.2rem;
            box-shadow: 0 8px 25px rgba(76, 175, 80, 0.4);
        }
        
        @keyframes slideDown {
            from { transform: translateY(-100%); opacity: 0; }
            to { transform: translateY(0); opacity: 1; }
        }
    </style>
</head>
<body>
    <nav>
        <div class="container">
            <div class="logo">🛍️ ShopHub</div>
            <div class="nav-right">
                <div class="nav-links">
                    <a href="/">Home</a>
                    <a href="/shop">Shop</a>
                </div>
            </div>
        </div>
    </nav>
    
    <div class="checkout-container">
        <h1>🛒 Your Cart</h1>
        
        {% if success %}
        <div class="success-message">
            ✅ Order placed successfully! Thank you for shopping with us!
        </div>
        {% endif %}
        
        {% if cart_items %}
        <div class="cart-items">
            {% for item in cart_items %}
            <div class="cart-item">
                <div class="item-info">
                    <div class="item-icon">{{ item.image }}</div>
                    <div class="item-details">
                        <h3>{{ item.name }}</h3>
                        <div class="item-price">₹{{ '%0.0f'|format(item.price)|replace('.0', '') }}</div>
                    </div>
                </div>
                <div class="item-actions">
                    <div class="quantity-control">
                        <button class="qty-btn" onclick="updateQuantity({{ item.id }}, -1)">-</button>
                        <span class="quantity">{{ item.quantity }}</span>
                        <button class="qty-btn" onclick="updateQuantity({{ item.id }}, 1)">+</button>
                    </div>
                    <button class="remove-btn" onclick="removeFromCart({{ item.id }})">Remove</button>
                </div>
            </div>
            {% endfor %}
        </div>
        
        <div class="summary">
            <h2>Order Summary</h2>
            <div class="summary-row">
                <span>Subtotal:</span>
                <span>₹{{ '%0.0f'|format(subtotal)|replace('.0', '') }}</span>
            </div>
            <div class="summary-row">
                <span>Tax (18% GST):</span>
                <span>₹{{ '%0.0f'|format(tax)|replace('.0', '') }}</span>
            </div>
            <div class="summary-row">
                <span>Total:</span>
                <span>₹{{ '%0.0f'|format(total)|replace('.0', '') }}</span>
            </div>
        </div>
        
        <form class="billing-form" method="POST" action="/checkout">
            <h2>Billing Information</h2>
            <br>
            <div class="form-group">
                <label for="name">Full Name</label>
                <input type="text" id="name" name="name" required>
            </div>
            <div class="form-group">
                <label for="email">Email</label>
                <input type="email" id="email" name="email" required>
            </div>
            <div class="form-group">
                <label for="address">Address</label>
                <input type="text" id="address" name="address" required>
            </div>
            <div class="form-row">
                <div class="form-group">
                    <label for="city">City</label>
                    <input type="text" id="city" name="city" required>
                </div>
                <div class="form-group">
                    <label for="zip">ZIP Code</label>
                    <input type="text" id="zip" name="zip" required>
                </div>
            </div>
            <div class="form-group">
                <label for="card">Card Number</label>
                <input type="text" id="card" name="card" placeholder="1234 5678 9012 3456" required>
            </div>
            <button type="submit" class="checkout-btn">Complete Purchase 💳</button>
        </form>
        
        {% else %}
        <div class="empty-cart">
            <div class="empty-cart-icon">🛒</div>
            <h2>Your cart is empty</h2>
            <br>
            <p>Add some products to get started!</p>
            <a href="/shop" class="shop-link">Start Shopping</a>
        </div>
        {% endif %}
    </div>
    
    <script>
        function updateQuantity(productId, change) {
            fetch('/update_quantity', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ product_id: productId, change: change })
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    location.reload();
                }
            });
        }
        
        function removeFromCart(productId) {
            fetch('/remove_from_cart', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ product_id: productId })
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    location.reload();
                }
            });
        }
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    cart = session.get('cart', {})
    cart_count = sum(cart.values())
    return render_template_string(HOME_TEMPLATE, cart_count=cart_count)

@app.route('/shop')
def shop():
    cart = session.get('cart', {})
    cart_count = sum(cart.values())
    return render_template_string(SHOP_TEMPLATE, products=PRODUCTS, cart_count=cart_count)

@app.route('/add_to_cart', methods=['POST'])
def add_to_cart():
    data = request.json
    product_id = data.get('product_id')
    
    if 'cart' not in session:
        session['cart'] = {}
    
    cart = session['cart']
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    session['cart'] = cart
    
    return jsonify({'success': True, 'cart_count': sum(cart.values())})

@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    if request.method == 'POST':
        # Process the order
        session['cart'] = {}
        return redirect(url_for('checkout', success=1))
    
    cart = session.get('cart', {})
    cart_items = []
    subtotal = 0
    
    for product_id, quantity in cart.items():
        product = next((p for p in PRODUCTS if p['id'] == int(product_id)), None)
        if product:
            item = product.copy()
            item['quantity'] = quantity
            cart_items.append(item)
            subtotal += product['price'] * quantity
    
    tax = subtotal * 0.18
    total = subtotal + tax
    success = request.args.get('success')
    
    return render_template_string(
        CHECKOUT_TEMPLATE, 
        cart_items=cart_items,
        subtotal=subtotal,
        tax=tax,
        total=total,
        success=success
    )

@app.route('/update_quantity', methods=['POST'])
def update_quantity():
    data = request.json
    product_id = str(data.get('product_id'))
    change = data.get('change')
    
    cart = session.get('cart', {})
    if product_id in cart:
        cart[product_id] += change
        if cart[product_id] <= 0:
            del cart[product_id]
    
    session['cart'] = cart
    return jsonify({'success': True})

@app.route('/remove_from_cart', methods=['POST'])
def remove_from_cart():
    data = request.json
    product_id = str(data.get('product_id'))
    
    cart = session.get('cart', {})
    if product_id in cart:
        del cart[product_id]
    
    session['cart'] = cart
    return jsonify({'success': True})

if __name__ == '__main__':
    app.run(debug=True)