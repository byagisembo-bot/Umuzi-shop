import json, os, threading, time
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
app = Flask(__name__)
CORS(app)
lock = threading.Lock()
DEFAULT_FOODS = [
  {"id": 1, "name": "Isombe + Ibirayi", "price": 2500, "cost": 1200, "stock": 20, "img": "", "desc": "Isombe ryiza cyane", "created": "Uyu munsi"},
  {"id": 2, "name": "Akabenz + Umuceri", "price": 3000, "cost": 1500, "stock": 20, "img": "", "desc": "Akabenz karyoshye", "created": "Uyu munsi"},
  {"id": 3, "name": "Ibishyimbo + Ibirayi", "price": 2000, "cost": 1000, "stock": 20, "img": "", "desc": "Ibishyimbo byiza", "created": "Uyu munsi"},
  {"id": 4, "name": "Inyama Zokeje + Ibirayi", "price": 4000, "cost": 2000, "stock": 15, "img": "", "desc": "Inyama nziza", "created": "Uyu munsi"},
]
def load_json(name, default):
    try:
        with open(name, 'r', encoding='utf-8') as f:
            d = json.load(f)
            if name == 'foods.json' and len(d) == 0:
                return DEFAULT_FOODS
            return d
    except:
        if name == 'foods.json':
            return DEFAULT_FOODS
        return default
def save_json(name, data):
    with lock:
        with open(name, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False)
@app.route('/api/chat')
def get_chat():
    return jsonify(load_json('chat.json', [])[-100:])
@app.route('/api/chat', methods=['POST'])
def post_chat():
    d = request.json
    chats = load_json('chat.json', [])
    d['id'] = int(time.time()*1000)
    chats.append(d)
    save_json('chat.json', chats[-100:])
    return jsonify({'ok': True})
@app.route('/api/chat/<int:cid>', methods=['DELETE'])
def del_chat(cid):
    chats = [c for c in load_json('chat.json', []) if c.get('id') != cid]
    save_json('chat.json', chats)
    return jsonify({'ok': True})
@app.route('/api/foods')
def get_foods():
    return jsonify(load_json('foods.json', DEFAULT_FOODS))
@app.route('/api/add-food', methods=['POST'])
def add_food():
    d = request.json
    foods = load_json('foods.json', DEFAULT_FOODS)
    d['id'] = int(time.time()*1000)
    foods.append(d)
    save_json('foods.json', foods)
    return jsonify({'ok': True})
@app.route('/api/edit-food', methods=['POST'])
def edit_food():
    d = request.json
    foods = load_json('foods.json', [])
    for f in foods:
        if str(f.get('id')) == str(d.get('id')):
            f['name'] = d.get('name', f['name'])
            f['price'] = d.get('price', f['price'])
            f['cost'] = d.get('cost', f['cost'])
            f['stock'] = d.get('stock', f['stock'])
            f['desc'] = d.get('desc', f.get('desc',''))
            f['img'] = d.get('img', f.get('img',''))
            break
    save_json('foods.json', foods)
    return jsonify({'ok': True})
@app.route('/api/delete-food', methods=['POST'])
def del_food():
    fid = request.json.get('id')
    foods = [f for f in load_json('foods.json', []) if str(f.get('id')) != str(fid)]
    save_json('foods.json', foods)
    return jsonify({'ok': True})
@app.route('/api/orders')
def get_orders():
    return jsonify(load_json('orders.json', []))
@app.route('/api/order', methods=['POST'])
def post_order():
    d = request.json
    orders = load_json('orders.json', [])
    d['id'] = int(time.time()*1000)
    orders.append(d)
    save_json('orders.json', orders)
    return jsonify({'ok': True})
@app.route('/api/clear-orders', methods=['POST'])
def clear_orders():
    save_json('orders.json', [])
    return jsonify({'ok': True})
@app.route('/')
def index():
    return send_from_directory('.', 'index.html')
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
