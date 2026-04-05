from flask import Flask, request, jsonify

app = Flask(__name__)
orders = []

@app.route('/order', methods=['POST'])
def place_order():
    data = request.json
    orders.append(data)
    return jsonify({"message": "Order placed", "orders": orders})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

@app.route('/')
def home():
    return "Order Service Running"