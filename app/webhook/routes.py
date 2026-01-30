from flask import Blueprint, json, request, jsonify
from datetime import datetime
from app.extensions import events_collection

webhook = Blueprint('Webhook', __name__, url_prefix='/webhook')

@webhook.route('/receiver', methods=['POST'])
def receiver():
    if request.headers.get('Content-Type') != 'application/json':
        return jsonify({'error': 'Unsupported Media Type'}), 415

    data = request.json
    event_type = request.headers.get('X-GitHub-Event')

    if not event_type:
        return jsonify({'error': 'No event type provided'}), 400

    payload = {}

    try:
        if event_type == 'push':
            # Handle Push Event
            payload = {
                'request_id': data['after'], # Commit hash
                'author': data['pusher']['name'],
                'action': 'PUSH',
                'from_branch': data['ref'].split('/')[-1], # e.g., 'refs/heads/master' -> 'master'
                'to_branch': data['ref'].split('/')[-1], # For push, usually same branch
                'timestamp': datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S UTC')
            }
        
        elif event_type == 'pull_request':
            # Handle Pull Request (Open or Synchronize/Edit)
            action = data['action']
            if action == 'closed' and data['pull_request'].get('merged'):
                # Handle Merge Event
                payload = {
                    'request_id': str(data['pull_request']['id']),
                    'author': data['pull_request']['user']['login'],
                    'action': 'MERGE',
                    'from_branch': data['pull_request']['head']['ref'],
                    'to_branch': data['pull_request']['base']['ref'],
                    'timestamp': datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S UTC')
                }
            elif action in ['opened', 'reopened']: # Simplified for PR submission
                 payload = {
                    'request_id': str(data['pull_request']['id']),
                    'author': data['pull_request']['user']['login'],
                    'action': 'PULL_REQUEST',
                    'from_branch': data['pull_request']['head']['ref'],
                    'to_branch': data['pull_request']['base']['ref'],
                    'timestamp': datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S UTC')
                }
            else:
                 return jsonify({'message': 'Event ignored'}), 200

        else:
             return jsonify({'message': 'Event type not handled'}), 200

        if payload:
            events_collection.insert_one(payload)
            return jsonify({'message': 'Event stored successfully'}), 201
        
        return jsonify({'message': 'No payload to store'}), 200

    except KeyError as e:
        return jsonify({'error': f'Missing key: {str(e)}'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500
