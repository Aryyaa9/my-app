from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import os

DATA_FILE = '/data/messages.json'

class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            response = {"message": "Welcome to My Course Work App!"}
            self.wfile.write(json.dumps(response).encode())
        
        elif self.path == '/messages':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            data = self.load_data()
            self.wfile.write(json.dumps(data).encode())
    
    def do_POST(self):
        if self.path.startswith('/messages/'):
            message = self.path.split('/')[-1]
            data = self.load_data()
            data['messages'].append(message)
            self.save_data(data)
            
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            response = {"status": "Message added", "message": message}
            self.wfile.write(json.dumps(response).encode())
    
    def load_data(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'r') as f:
                return json.load(f)
        return {"messages": []}
    
    def save_data(self, data):
        with open(DATA_FILE, 'w') as f:
            json.dump(data, f, indent=2)

if __name__ == '__main__':
    server = HTTPServer(('0.0.0.0', 5000), SimpleHandler)
    print("Server running on port 5000...")
    server.serve_forever()
