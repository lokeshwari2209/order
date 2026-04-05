from flask import Flask, jsonify

app = Flask(__name__)
orders = [{"id":1,"item":"Book"}]

@app.route('/cancel/<int:id>', methods=['DELETE'])
def cancel_order(id):
    global orders
    orders = [o for o in orders if o["id"] != id]
    return jsonify({"message": "Order cancelled", "orders": orders})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)

@app.route('/')
def home():
    return "Order Service Running"