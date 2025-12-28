import socket, json

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(("127.0.0.1", 9000))
server_socket.listen(5)

while True:
    client_socket, addr = server_socket.accept()
    request = client_socket.recv(1024).decode()
    header, body = request.split("\r\n\r\n", 1)
    if "GET" in header:
        response = (
            "HTTP/1.1 200 OK\r\n"
            "Content-Type: text/html\r\n"
            "Connection: close\r\n"
            "\r\n"
        )
        client_socket.send(response.encode())
        client_socket.close()
    elif "POST" in header:
        try:
            json_body = json.loads(body)
            server_answer = json_body[0] / json_body[1]
            response = (
                "HTTP/1.1 200 OK\r\n"
                "Content-Type: text/plain\r\n"
                "\r\n"
                f"{server_answer}"
            )
            client_socket.send(response.encode())
            client_socket.close()
        except json.JSONDecodeError, TypeError:
            response = (
                "HTTP/1.1 400 Bad Request\r\n"
                "Content-Type: text/plain\r\n"
                "\r\n"
                "Error 400: Invalid JSON format"
            )
            client_socket.send(response.encode())
            client_socket.close()
        except ZeroDivisionError:
            response = (
                "HTTP/1.1 500 Internal Server Error\r\n"
                "Content-Type: text/plain\r\n"
                "\r\n"
                "Error 500: Internal server error: division by zero"
            )
            client_socket.send(response.encode())
            client_socket.close()
