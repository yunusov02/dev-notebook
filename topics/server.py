import socket



server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server.bind(('localhost', 8080))
server.listen()

print("Listening on port 8080...")


while True:
    client_socket, client_address = server.accept()
    print(f"Connection from {client_address}")

    request = client_socket.recv(1024).decode('utf-8')
    print(f"Request: {request}")

    response = "HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\n\r\nHello, World!"
    client_socket.sendall(response.encode('utf-8'))

    client_socket.close()





