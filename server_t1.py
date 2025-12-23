import socket
import threading
import re

def evaluate_expression(expression):
    tokens = expression.split()
    
    values = []
    operators = []
    
    for token in tokens:
        if re.match(r'^-?\d+(\.\d+)?$', token):  # Check if it's a number
            values.append(float(token))
        else:
            operators.append(token)
    
    precedence_1 = {'*', '/', '%'}
    precedence_2 = {'+', '-'}
    
    # Step 1: Process precedence-1 operators
    i = 0
    while i < len(operators):
        if operators[i] in precedence_1:
            if operators[i] == '*':
                values[i] *= values[i + 1]
            elif operators[i] == '/':
                values[i] /= values[i + 1]
            elif operators[i] == '%':
                values[i] %= values[i + 1]
            values.pop(i + 1)
            operators.pop(i)
        else:
            i += 1
    
    # Step 2: Process precedence-2 operators
    i = 0
    while i < len(operators):
        if operators[i] == '+':
            values[i] += values[i + 1]
        elif operators[i] == '-':
            values[i] -= values[i + 1]
        values.pop(i + 1)
        operators.pop(i)
    
    return values[0]

def handle_client(client_socket):
    while True:
        expression = client_socket.recv(1024).decode().strip()
        if expression.upper() == "END":
            print("Client requested termination. Closing connection...")
            client_socket.send("TERMINATING SERVER".encode())
            client_socket.close()
            break
        try:
            result = evaluate_expression(expression)
            client_socket.send(f"RESULT: {result}".encode())
        except Exception as e:
            client_socket.send("ERROR: Invalid Expression".encode())

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(("0.0.0.0", 12345))
    server.listen(5)
    print("Server listening on port 12345...")

    while True:
        client_socket, addr = server.accept()
        print(f"Connection from {addr} established.")
        client_handler = threading.Thread(target=handle_client, args=(client_socket,))
        client_handler.start()

if __name__ == "__main__":
    start_server()
