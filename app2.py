
from flask import Flask, jsonify, request
app = Flask(__name__)
books = [
{"id": 1, "title": "Python Crash Course", "author": "Eric Matthes", "price": 450},
{"id": 2, "title": "Automate the Boring Stuff", "author": "Al Sweigart", "price": 380},
{"id": 3, "title": "Fluent Python", "author": "Luciano Ramalho", "price": 520},
]

@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Resource not available"}), 404
@app.route('/books', methods=['GET'])
def get_books():
    result=books.copy()
    author = request.args.get("author")
    if author:
        result=[b for b in result if b["author"].lower()==author.lower()]
        if not result:
            return jsonify({"message":"No books found for this author new 1"})


    return jsonify (result),200

if __name__=="__main__":
    app.run(debug=True,port=8000)
