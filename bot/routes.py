from flask import jsonify, request, render_template
from flask_cors import CORS
from .engine import BotEngine


engine = BotEngine()


def setup_routes(app):
    CORS(app)

    @app.route('/')
    def index():
        return render_template('index.html')

    @app.route('/api/chat', methods=['POST'])
    def chat():
        data = request.json
        session_id = data.get('session_id')
        message = data.get('message', '')
        response = engine.process_message(session_id, message)
        return jsonify({'response': response})

    @app.route('/api/health')
    def health_check():
        return jsonify({'status': 'healthy'})

    @app.route('/api/stats')
    def stats():
        return jsonify({'total_sessions': len(engine.sessions)})