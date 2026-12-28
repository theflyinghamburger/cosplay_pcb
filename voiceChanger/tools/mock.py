import http.server,re,json,sys,urllib.parse as u
t=open(sys.argv[1]).read(); page=re.search(r'R"HTML\((.*)\)HTML"',t,re.S).group(1).encode()
s=dict(mode=2,volume=30,gain=12,gate=-45,pitch=75,robot=70,level=-28,lost=0)
class H(http.server.BaseHTTPRequestHandler):
    def r(self,c,b=b'',t='text/html'): self.send_response(c); self.send_header('Content-Type',t); self.send_header('Content-Length',str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self): self.r(200,page) if self.path=='/' else self.r(200,json.dumps(s).encode(),'application/json')
    def log_message(self,*a): pass
http.server.HTTPServer(('127.0.0.1',8931),H).serve_forever()
