from http.server import BaseHTTPRequestHandler, HTTPServer

class MyServer(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        html = """
        <html>
        <head>
            <title>Software Companies</title>
        </head>
        <body>
        <table border="1" cellpadding="10" cellspacing="5">
            <caption>
                Top 5 Revenue Generating Software Companies
            </caption>
            <tr>
                <th>s.no</th>
                <th>companies</th>
                <th>revenue</th>
            </tr>
            <tr>
                <th>1</th>
                <th>Microsoft</th>
                <th>65 billion</th>
            </tr>
            <tr>
                <th>2</th>
                <th>oracle</th>
                <th>29.6 billion</th>
            </tr>
            <tr>
                <th>3</th>
                <th>IBM</th>
                <th>29.1 billion</th>
            </tr>
            <tr>
                <th>4</th>
                <th>SAP</th>
                <th>6.4 billion</th>
            </tr>
            <tr>
                <th>5</th>
                <th>symantec</th>
                <th>5.6 billion</th>
            </tr>
        </table>
        </body>
        </html>
        """
        self.wfile.write(html.encode())

server_address = ("localhost", 8000)
httpd = HTTPServer(server_address, MyServer)
print("my webserver is running...")
httpd.serve_forever()