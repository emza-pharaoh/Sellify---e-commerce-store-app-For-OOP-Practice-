from flask import Flask, render_template, request, redirect, url_for
from models.product import Product
from models.cart import Cart
from models.store import Store

app = Flask(__name__)

store = Store()
cart = Cart()

#Add Some Sample Products
store.add_product(Product(1, "Jersy", 480, "Stay Warm For Winter with this Mink texture Jersey"))
store.add_product(Product(2, "Denim Jeans", 699, "100% Denim - Durable quality"))
store.add_product(Product(3, "T-Shirt", 299, "100% Cotton - High quality and Durability you can trust!"))


