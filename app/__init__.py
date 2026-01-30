from flask import Flask
from app.webhook.routes import webhook

def create_app():
    app = Flask(__name__)
    
    # registering all the blueprints
    app.register_blueprint(webhook)
    
    from app.main.routes import main
    app.register_blueprint(main)
    
    return app
