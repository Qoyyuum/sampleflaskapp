from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>Welcome to My Simple Flask App!</h1><p>This app is ready to be deployed on Coolify!</p>"

@app.route('/api/status')
def status():
    return jsonify({
        'status': 'success',
        'message': 'Flask app is running!',
        'version': '1.0.0'
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
