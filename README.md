## base.html
```

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Spice Garden Restaurant</title>
    <style>
        * { box-sizing: border-box; }
        body { margin: 0; font-family: Arial, sans-serif; color: #29231f; background: #fffaf4; }
        header { background: #291b16; color: white; padding: 18px 7%; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 12px; }
        .brand { font-size: 23px; font-weight: bold; color: #f4c27a; letter-spacing: .5px; }
        nav a { color: white; text-decoration: none; margin-left: 22px; font-size: 15px; }
        nav a:hover { color: #f4c27a; }
        .hero { min-height: 390px; padding: 85px 8%; display: flex; align-items: center; background: linear-gradient(90deg, rgba(25,15,10,.88), rgba(25,15,10,.25)), url('https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?auto=format&fit=crop&w=1600&q=80') center/cover; color: white; }
        .hero-content { max-width: 600px; }
        .hero h1 { font-size: clamp(38px, 6vw, 62px); margin: 0 0 15px; }
        .hero p { font-size: 18px; line-height: 1.6; }
        .button { display: inline-block; margin-top: 12px; padding: 12px 21px; background: #c87936; color: white; text-decoration: none; border-radius: 5px; font-weight: bold; }
        .section { max-width: 1100px; margin: auto; padding: 48px 22px; }
        .section h2 { text-align: center; color: #703b22; font-size: 30px; margin-top: 0; }
        .intro { text-align: center; max-width: 720px; margin: auto; line-height: 1.8; color: #655b54; }
        .features { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 18px; margin-top: 30px; }
        .feature, .menu-card { background: white; border: 1px solid #f0e3d6; border-radius: 9px; padding: 22px; box-shadow: 0 4px 14px #4b2c1710; }
        .feature h3 { color: #9b542b; margin-top: 0; }
        footer { text-align: center; background: #291b16; color: #eee; padding: 22px; margin-top: 30px; }
        .menu-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 18px; }
        .menu-card h3 { margin: 0 0 8px; color: #713d23; }
        .price { color: #a85d2d; font-weight: bold; font-size: 18px; }
        .category { color: #96745e; text-transform: uppercase; font-size: 12px; letter-spacing: 1px; }
        form { max-width: 600px; margin: auto; }
        label { display: block; margin: 14px 0 6px; font-weight: bold; }
        input, textarea { width: 100%; padding: 12px; border: 1px solid #d9c9bb; border-radius: 5px; font: inherit; }
        textarea { min-height: 120px; resize: vertical; }
        button { border: 0; cursor: pointer; font-size: 15px; }
        .message { max-width: 600px; margin: 10px auto; padding: 12px; border-radius: 5px; background: #e7f6e9; color: #236331; }
        .error { background: #fdeaea; color: #922b2b; }
        @media(max-width: 600px) { header { justify-content: center; } nav a { margin: 0 8px; } .hero { min-height: 330px; } }
    </style>
</head>
<body>
<header>
    <div class="brand">SPICE GARDEN</div>
    <nav>
        <a href="{% url 'home' %}">Home</a>
        <a href="{% url 'menu' %}">Menu</a>
        <a href="{% url 'contact' %}">Contact</a>
    </nav>
</header>
{% if messages %}
    {% for message in messages %}
        <div class="message {% if message.tags == 'error' %}error{% endif %}">{{ message }}</div>
    {% endfor %}
{% endif %}
{% block content %}{% endblock %}
<footer>
    <p>Spice Garden Restaurant | Fresh Food, Happy Moments</p>
    <small>Open daily: 11:00 AM – 10:30 PM</small>
</footer>
</body>
</html>
```
## contact.html
```
{% extends "restaurant/base.html" %}
{% block content %}
<section class="section">
    <h2>Contact Us</h2>
    <p class="intro">Have a question or want to share your feedback? Send us a message.</p>
    <form method="post">
        {% csrf_token %}
        <label for="name">Your Name</label>
        <input id="name" name="name" type="text" placeholder="Enter your name" required>
        <label for="email">Email Address</label>
        <input id="email" name="email" type="email" placeholder="Enter your email" required>
        <label for="message">Message</label>
        <textarea id="message" name="message" placeholder="Write your message" required></textarea>
        <button class="button" type="submit">Send Message</button>
    </form>
</section>
{% endblock %}
```
## home.html
```
{% extends "restaurant/base.html" %}
{% block content %}
<section class="hero">
    <div class="hero-content">
        <h1>Good Food.<br>Great Memories.</h1>
        <p>Welcome to Spice Garden, where delicious flavors, fresh ingredients and warm hospitality come together.</p>
        <a class="button" href="{% url 'menu' %}">Explore Our Menu</a>
    </div>
</section>
<section class="section">
    <h2>Welcome to Spice Garden</h2>
    <p class="intro">Enjoy a wonderful dining experience with tasty dishes prepared using fresh ingredients. Whether you are meeting family or friends, we have something special for everyone.</p>
    <div class="features">
        <div class="feature"><h3>Fresh Ingredients</h3><p>We prepare our dishes with carefully selected fresh ingredients.</p></div>
        <div class="feature"><h3>Delicious Menu</h3><p>Choose from a variety of starters, main courses, desserts and drinks.</p></div>
        <div class="feature"><h3>Warm Hospitality</h3><p>Relax and enjoy friendly service in a comfortable atmosphere.</p></div>
    </div>
</section>
{% endblock %}
```
## menu.html
```
{% extends "restaurant/base.html" %}
{% block content %}
<section class="section">
    <h2>Our Menu</h2>
    <p class="intro">A selection of customer favorites made with care. Prices are displayed in Indian rupees.</p>
    <div class="menu-grid">
        {% for item in menu_items %}
        <article class="menu-card">
            <div class="category">{{ item.category }}</div>
            <h3>{{ item.name }}</h3>
            <p>{{ item.description }}</p>
            <div class="price">{{ item.price }}</div>
        </article>
        {% endfor %}
    </div>
</section>
{% endblock %}
```
