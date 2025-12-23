import socket

SERVER_IP = "127.0.0.1"  # Change this to the actual server IP if needed
PORT = 12345

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
    client_socket.connect((SERVER_IP, PORT))
    print(f"Connected to server at {SERVER_IP}:{PORT}")

    while True:
        message = input("Enter an expression (or 'END' to exit): ").strip()
        client_socket.sendall(message.encode())

        data = client_socket.recv(1024).decode()
        if not data or message.upper() == "END":
            print(f"Received from server: {data}")
            print("Connection closed.")
            break

        print(f"Received from server: {data}")
