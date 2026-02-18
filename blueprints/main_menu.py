from flask import Blueprint, current_app as app

main_menu = Blueprint('main_menu', __name__)

@main_menu.route('/')
def index():
    return "Hello from Menu 1"
