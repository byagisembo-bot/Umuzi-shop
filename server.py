import os
import json, os, time
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse

def load(f):
    try:
        with open(f) as x: return json.load(x)
    except: return []

def save(f,d):
    with open(f,'w') as x: json.dump(d,x)

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        p=urlparse(self.path).path
        if p=='/':
            self.send_response(200); self.send_header('Content-Type','text/html'); self.end_headers()
            self.wfile.write(open('index.html','rb').read())
        elif p=='/api/foods':
            self.send_response(200); self.send_header('Content-Type','application/json'); self.send_header('Access-Control-Allow-Origin','*'); self.end_headers(); self.wfile.write(json.dumps(load('foods.json')).encode())
        elif p=='/api/orders':
            self.send_response(200); self.send_header('Content-Type','application/json'); self.send_header('Access-Control-Allow-Origin','*'); self.end_headers(); self.wfile.write(json.dumps(load('orders.json')).encode())
        elif p=='/api/chat':
            self.send_response(200); self.send_header('Content-Type','application/json'); self.send_header('Access-Control-Allow-Origin','*'); self.end_headers(); self.wfile.write(json.dumps(load('chat.json')).encode())
        else:
            self.send_response(404); self.end_headers()

    def do_POST(self):
        p=urlparse(self.path).path
        length=int(self.headers.get('Content-Length',0))
        body=self.rfile.read(length)
        try:
            data=json.loads(body.decode() or '{}')
        except:
            data={}
        if p=='/api/orders':
            orders=load('orders.json')
            data['id']=int(time.time()*1000)
            orders.append(data)
            save('orders.json',orders)
        elif p=='/api/chat':
            chats=load('chat.json')
            data['id']=int(time.time()*1000)
            chats.append(data)
            save('chat.json',chats)
        elif p=='/api/foods':
            foods=load('foods.json')
            foods.append(data)
            save('foods.json',foods)
        self.send_response(200); self.send_header('Content-Type','application/json'); self.send_header('Access-Control-Allow-Origin','*'); self.end_headers(); self.wfile.write(b'{"success": true}')

    def do_DELETE(self):
        p=urlparse(self.path).path
        if p.startswith('/api/chat/'):
            try:
                msg_id=int(p.split('/')[-1])
                msgs=load('chat.json')
                new_msgs=[m for m in msgs if m.get('id')!=msg_id]
                save('chat.json',new_msgs)
                # Gerageza na messages.json niba ihari
                try:
                    msgs2=load('messages.json')
                    new2=[m for m in msgs2 if m.get('id')!=msg_id]
                    if len(new2)!=len(msgs2):
                        save('messages.json',new2)
                except:
                    pass
                self.send_response(200); self.send_header('Content-Type','application/json'); self.send_header('Access-Control-Allow-Origin','*'); self.end_headers(); self.wfile.write(b'{"success": true}')
            except:
                self.send_response(500); self.end_headers()
            return
        self.send_response(404); self.end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin','*')
        self.send_header('Access-Control-Allow-Methods','GET, POST, DELETE, OPTIONS')
        self.send_header('Access-Control-Allow-Headers','Content-Type')
        self.end_headers()

    def log_message(self, format, *args):
        return

port=int(os.environ.get('PORT',10000))
HTTPServer(('0.0.0.0',port),H).serve_forever()
