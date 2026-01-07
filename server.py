import socket
from urllib.parse import unquote

HOST = '127.0.0.1'
PORT = 8080

def handle_client(client_socket):
    try:
        # Receive data (Request)
        request_data = client_socket.recv(1024).decode('utf-8')
        if not request_data: return

        # Split Header and Body
        if '\r\n\r\n' in request_data:
            header_part, body_part = request_data.split('\r\n\r\n', 1)
        else:
            header_part = request_data
            body_part = ""

        # Parse Method and Path
        request_lines = header_part.split('\r\n')
        first_line = request_lines[0] 
        try:
            method, path, _ = first_line.split()
        except ValueError: return

        # --- TERMINAL LOGGING ---
        # Only log if it's NOT a css file
        if not path.endswith('.css'):
            # Display '/index.html' instead of just '/' for clarity
            display_path = '/index.html' if path == '/' else path
            print(f"{method} {display_path}")

        # === HANDLE GET REQUEST ===
        if method == 'GET':
            # Resolve file path
            file_path = path.lstrip('/')
            if path == '/': file_path = 'index.html'
            
            # Determine Content-Type
            content_type = "text/html"
            if file_path.endswith('.css'):
                content_type = "text/css"
            
            # Read file and send response
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                response = f"HTTP/1.1 200 OK\r\nContent-Type: {content_type}; charset=utf-8\r\n\r\n{content}"
            except FileNotFoundError:
                response = "HTTP/1.1 404 Not Found\r\n\r\n<h1>404 File Not Found</h1>"
            
            client_socket.sendall(response.encode('utf-8'))

        # === HANDLE POST REQUEST ===
        elif method == 'POST':
            # Decode and Parse Body
            decoded_body = unquote(body_part.replace('+', ' '))
            params = decoded_body.split('&')
            
            table_rows = ""
            for param in params:
                if '=' in param:
                    key, value = param.split('=', 1)
                    # Print details to Terminal
                    print(f"   > {key}: {value}")
                    
                    # Generate HTML row
                    table_rows += f'<div class="data-row"><span class="data-key">{key}</span><span class="data-value">{value}</span></div>'
            
            # Separator line in terminal
            print("   -----------------------")

            # Generate HTML Response (Success Page)
            response_body = f"""
            <!DOCTYPE html>
            <html lang="en">
            <head>
                <meta charset="UTF-8">
                <title>Transaction Result</title>
                <link rel="stylesheet" href="style.css">
            </head>
            <body>
                <div class="card">
                    <div class="header success">
                        <h1>Request Processed</h1>
                        <div style="font-size: 12px; margin-top: 5px;">Status: 200 OK</div>
                    </div>
                    <div class="content">
                        <div style="color: #586069; font-weight: bold; margin-bottom: 15px;">RECEIVED PAYLOAD:</div>
                        {table_rows}
                        <a href="/" class="btn btn-primary">RETURN TO CONSOLE</a>
                        <div class="raw-data">Raw Signature: {body_part}</div>
                    </div>
                </div>
            </body>
            </html>
            """
            response = f"HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\n\r\n{response_body}"
            client_socket.sendall(response.encode('utf-8'))

    except Exception as e:
        print(f"Error: {e}")
    finally:
        client_socket.close()

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(5)
    print(f"🚀 Server running at http://{HOST}:{PORT}")
    print("---------------------------------------")
    
    while True:
        try:
            client, addr = server.accept()
            handle_client(client)
        except KeyboardInterrupt:
            break

if __name__ == "__main__":
    start_server()