from flask import Blueprint, current_app as app

menu2_blueprint = Blueprint('menu2', __name__)

@menu2_blueprint.route('/')
def index():
    return "Hello from Menu 2"
