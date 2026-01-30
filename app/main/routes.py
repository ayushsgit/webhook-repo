from flask import Blueprint, render_template, jsonify
from app.extensions import events_collection

main = Blueprint('main', __name__)

@main.route('/')
def index():
    return render_template('index.html')

@main.route('/api/events', methods=['GET'])
def get_events():
    # Fetch latest 10 events, sorted by natural insertion order (or we can add a created_at field if strict ordering is needed beyond default)
    # Using _id which contains timestamp naturally for sorting
    events = list(events_collection.find().sort('_id', -1).limit(10))
    
    # Convert ObjectId to string for JSON serialization
    for event in events:
        event['_id'] = str(event['_id'])
    
    return jsonify(events)
