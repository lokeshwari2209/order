from flask import Flask, jsonify

app = Flask(__name__)
orders = [{"id":1,"item":"Book"}]

@app.route('/orders', methods=['GET'])
def view_orders():
    return jsonify(orders)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)

@app.route('/')
def home():
    return "Order Service Running"