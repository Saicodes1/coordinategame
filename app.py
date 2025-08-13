from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

PASSWORD_COORD = (199, 185)
PASSWORD = "ac!lov@smemes"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/check', methods=['POST'])
def check():
    data = request.get_json()
    x = data.get('x')
    y = data.get('y')
    if (x, y) == PASSWORD_COORD:
        return jsonify({"success": True, "password": PASSWORD})
    else:
        return jsonify({"success": False, "message": f"Wrong coordinate ({x},{y})"})


if __name__ == "__main__":
    app.run(debug=True)
