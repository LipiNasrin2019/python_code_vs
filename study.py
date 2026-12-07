
from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory data store
students = [
    {"id": 1, "name": "Aarav", "grade": "A", "email": "aarav@school.com"},
    {"id": 2, "name": "Priya", "grade": "B", "email": "priya@school.com"},
    {"id": 3, "name": "Rohan", "grade": "A", "email": "rohan@school.com"}
]

# Auto-increment ID counter
next_id = 4


# 1. GET /students - Return all students
@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students), 200


# 2. GET /students/<id> - Return student by ID
@app.route('/students/<int:id>', methods=['GET'])
def get_student(id):

    for student in students:
        if student["id"] == id:
            return jsonify(student), 200

    return jsonify({"error": "Student not found"}), 404


# 3. POST /students - Create a new student
@app.route('/students', methods=['POST'])
def create_student():
    global next_id

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        data = {}

    # Check required fields
    required_fields = ["name", "grade", "email"]

    for field in required_fields:
        if field not in data:
            return jsonify({
                "error": f"Missing required field: {field}"
            }), 400

    # Create new student
    new_student = {
        "id": next_id,
        "name": data["name"],
        "grade": data["grade"],
        "email": data["email"]
    }

    # Add student to list
    students.append(new_student)

    # Increment ID
    next_id += 1

    return jsonify(new_student), 201


# 4. PUT /students/<id> - Update student
@app.route('/students/<int:id>', methods=['PUT'])
def update_student(id):

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON body"}), 400

    for student in students:
        if student["id"] == id:

            student["name"] = data.get("name", student["name"])
            student["grade"] = data.get("grade", student["grade"])
            student["email"] = data.get("email", student["email"])

            return jsonify(student), 200

    return jsonify({"error": "Student not found"}), 404


# 5. DELETE /students/<id> - Delete student
@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):

    for student in students:
        if student["id"] == id:

            students.remove(student)

            return jsonify({
                "message": "Student deleted"
            }), 200

    return jsonify({"error": "Student not found"}), 404


# Run Flask application
if __name__ == '__main__':
    app.run(debug=True)
