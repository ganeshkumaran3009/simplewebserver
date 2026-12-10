# EX01 Developing a Simple Webserver
## Date: 30 Sep 2026

## AIM:
To develop a simple webserver to serve html pages and display the Windows Specifications of your Laptop.

## DESIGN STEPS:
### Step 1: 
HTML content creation.

### Step 2:
Design of webserver workflow.

### Step 3:
Implementation using Python code.

### Step 4:
Import the necessary modules.

### Step 5:
Define a custom request handler.

### Step 6:
Start an HTTP server on a specific port.

### Step 7:
Run the Python script to serve web pages.

### Step 8:
Serve the HTML pages.

### Step 9:
Start the server script and check for errors.

### Step 10:
Open a browser and navigate to http://127.0.0.1:8000 (or the assigned port).

## PROGRAM:
```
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
```

## OUTPUT:
![alt text](image.png)

## RESULT:
The program for implementing simple webserver is executed successfully.
