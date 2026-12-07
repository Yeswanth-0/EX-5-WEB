from django.shortcuts import render
from django.contrib import messages

def home(request):
    return render(request, "restaurant/home.html")

def menu(request):
    menu_items = [
        {"category": "Starters", "name": "Paneer Tikka", "description": "Soft paneer cubes marinated with spices and grilled.", "price": "₹180"},
        {"category": "Starters", "name": "Crispy Corn", "description": "Golden crispy corn tossed with herbs and spices.", "price": "₹150"},
        {"category": "Main Course", "name": "Veg Fried Rice", "description": "Fragrant rice tossed with fresh vegetables.", "price": "₹190"},
        {"category": "Main Course", "name": "Paneer Butter Masala", "description": "Paneer cooked in a rich and creamy tomato gravy.", "price": "₹230"},
        {"category": "Main Course", "name": "Chicken Biryani", "description": "Aromatic basmati rice layered with flavorful chicken.", "price": "₹260"},
        {"category": "Desserts", "name": "Chocolate Brownie", "description": "Warm chocolate brownie served as a sweet treat.", "price": "₹120"},
        {"category": "Desserts", "name": "Gulab Jamun", "description": "Soft milk dumplings in fragrant sugar syrup.", "price": "₹90"},
        {"category": "Drinks", "name": "Fresh Lime Soda", "description": "Refreshing lime drink served chilled.", "price": "₹70"},
    ]
    return render(request, "restaurant/menu.html", {"menu_items": menu_items})

def contact(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        message = request.POST.get("message", "").strip()
        if name and email and message:
            messages.success(request, "Thank you! Your message has been received.")
        else:
            messages.error(request, "Please fill in all the fields.")
    return render(request, "restaurant/contact.html")
