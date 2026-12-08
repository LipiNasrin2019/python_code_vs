from flask import Flask, jsonify

# Create Flask application
app = Flask(__name__)

# Global variable to track status requests
request_count = 0


# 1. GET / - Welcome API
@app.route('/', methods=['GET'])
def home():
    response = {
        "message": "Welcome to the EXCITING Flask world API!",
        "version": "1.0"
    }
    return jsonify(response), 200


# 2. GET /about - Developer Information
@app.route('/about', methods=['GET'])
def about():
    response = {
        "developer": "Lipi Nasrin",
        "course": "Python Fundamentals"
    }
    return jsonify(response), 200


# 3. GET /greet/<name> - Personalized Greeting
@app.route('/greet/<name>', methods=['GET'])
def greet(name):
    response = {
        "greeting": f"Hello, {name}! Welcome to our API."
    }
    return jsonify(response), 200


# 4. GET /square/<int:number> - Calculate Square
@app.route('/square/<int:number>', methods=['GET'])
def square(number):
    response = {
        "number": number,
        "square": number ** 2
    }
    return jsonify(response), 200


# 5. GET /status - API Status and Request Count
@app.route('/status', methods=['GET'])
def status():
    global request_count

    request_count += 1

    response = {
        "status": "running",
        "request_count": request_count
    }
    return jsonify(response), 200


# 6. GET /health - Health Check
@app.route('/health', methods=['GET'])
def health():
    response = {
        "healthy": True
    }
    return jsonify(response), 200


# Run Flask application
if __name__ == '__main__':
    app.run(debug=True)
