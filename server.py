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
    def do_    def do_DELETE(self):
        p = urlparse(self.path).path
        if p.startswith('/api/chat/'):
            try:
                msg_id = int(p.split('/')[-1])
                for fname in ['chat.json', 'messages.json']:
                    try:
                        msgs = load(fname)
                        new_msgs = [m for m in msgs if m.get('id') != msg_id]
                        if len(new_msgs) != len(msgs):
                            save(fname, new_msgs)
                            break
                    except:
                        pass
                self.send_response(200)
                self.send_header('Content-Type','application/json')
                self.send_header('Access-Control-Allow-Origin','*')
                self.end_headers()
                self.wfile.write(b'{"success": true}')
            except:
                self.send_response(500); self.end_headers()
            returnGET(self):
        p=urlparse(self.path).path
        if p=='/':
            self.send_response(200); self.send_header('Content-Type','text/html'); self.end_headers()
            self.wfile.write(open('index.html','rb').read())
        elif p=='/api/foods':
            self.send_response(200); self.send_header('Content-Type','application/json'); self.send_header('Access-Control-Allow-Origin','*'); self.end_headers(); self.wfile.write(json.dumps(load('foods.json')).encode())
        elif p=='/api/orders':
            self.send_response(200); self.send_header('Content-Type','application/json'); self.send_header('Access-Control-Allow-Origin','*'); self.end_headers(); self.wfile.write(json.dumps(load('orders.json')).encode())
        elif p=='/api/chat':
            print('CHAT GET - messages:', len(load('chat.json')))
            self.send_response(200); self.send_header('Content-Type','application/json'); self.send_header('Access-Control-Allow-Origin','*'); self.end_headers(); self.wfile.write(json.dumps(load('chat.json')).encode())
        else:
            self.send_response(404); self.end_headers()
    def do_POST(self):
        p=urlparse(self.path).path
        l=int(self.headers.get('Content-Length',0)); b=self.rfile.read(l)
        try: d=json.loads(b.decode())
        except: d={}
        print('POST',p,'->',str(d)[:100])
        self.send_response(200); self.send_header('Content-Type','application/json'); self.send_header('Access-Control-Allow-Origin','*'); self.end_headers()
        if p=='/api/add-food':
            foods=load('foods.json'); d['id']=int(time.time()*1000); foods.append(d); save('foods.json',foods); self.wfile.write(json.dumps({'ok':True}).encode())
        elif p=='/api/delete-food':
            foods=[f for f in load('foods.json') if str(f.get('id'))!=str(d.get('id'))]; save('foods.json',foods); self.wfile.write(json.dumps({'ok':True}).encode())
        elif p=='/api/order':
            orders=load('orders.json'); d['id']=int(time.time()*1000); orders.append(d); save('orders.json',orders); self.wfile.write(json.dumps({'ok':True}).encode())
        elif p=='/api/clear-orders':
            save('orders.json',[]); self.wfile.write(json.dumps({'ok':True}).encode())
        elif p=='/api/chat':
            chats=load('chat.json'); d['id']=int(time.time()*1000); chats.append(d); save('chat.json',chats); print('CHAT SAVED! Total:',len(chats)); self.wfile.write(json.dumps({'ok':True,'count':len(chats)}).encode())
        else: self.wfile.write(json.dumps({'ok':True}).encode())
    def log_message(self,*a): pass
print('SERVER YAKOZE - http://localhost:3000')
HTTPServer(('0.0.0.0',int(os.environ.get('PORT', 3000))),H).serve_forever()
