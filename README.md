# TASK 1: Client-Server Calculator

## Overview
This project implements a **Client-Server Based Calculator** that enables users to send mathematical expressions to a server for evaluation. The server processes the expression following **BODMAS rules** (Brackets, Orders, Division, Multiplication, Addition, Subtraction) and returns the computed result to the client.

## Project Objective
- Establish a reliable TCP socket connection between client and server
- Implement expression evaluation with proper operator precedence
- Demonstrate basic network communication and client-server architecture
- Support multiple queries in a single session

## Features
✅ **Mathematical Operations**: Supports addition (+), subtraction (-), multiplication (*), division (/), and modulo (%)  
✅ **BODMAS Compliance**: Evaluates expressions while maintaining correct operator precedence  
✅ **Numeric Support**: Handles both integer and floating-point calculations  
✅ **Expression Complexity**: Can process up to 20 operands in a single expression  
✅ **Graceful Termination**: Uses `"END"` command to close connection and terminate server  
✅ **Multiple Queries**: Client can send multiple expressions until termination  

## How It Works

### Communication Flow
1. **Client** sends a mathematical expression to the server
2. **Server** evaluates the expression following BODMAS rules
3. **Server** sends the result back to the client
4. **Client** displays the result in format: `RESULT: <computed_value>`
5. Process repeats until `"END"` is sent to terminate the connection

### Example Session
```
Enter an expression (or 'END' to exit): 1 + 5 * 2 - 1 + 10
Received from server: RESULT: 20

Enter an expression (or 'END' to exit): 100 / 5 + 3 * 2
Received from server: RESULT: 26

Enter an expression (or 'END' to exit): END
Received from server: TERMINATING SERVER
Connection closed.
```

## File Structure
```
TASK1/
├── client_t1.py        # Client application
├── server_t1.py        # Server application
├── T1readme.txt        # Original task description
├── TASK_1.pcap         # Network traffic capture file
└── README.md           # This file
```

## Technical Details

### Architecture
- **Protocol**: TCP/IP (Socket Programming)
- **Server Port**: 12345
- **Server IP**: 127.0.0.1 (localhost)
- **Communication Type**: Synchronous (request-response)

### Client Implementation (`client_t1.py`)
```python
import socket

SERVER_IP = "127.0.0.1"  # Localhost
PORT = 12345

# Connect to server
client_socket.connect((SERVER_IP, PORT))

# Send expression
client_socket.sendall(expression.encode())

# Receive result
data = client_socket.recv(1024).decode()
```

### Server Implementation (`server_t1.py`)
- Listens on port 12345
- Accepts client connections
- Evaluates received expressions using Python's `eval()` function
- Sends results back to client
- Handles termination signal

## Installation & Setup

### Prerequisites
- **Python 3.x** installed on your system
- Basic terminal/command prompt access
- No external dependencies required

### Installation Steps
1. Clone or download the project files
2. Navigate to the TASK1 directory
3. Ensure both `client_t1.py` and `server_t1.py` are in the same directory

## How to Run

### Step 1: Start the Server
Open a terminal and run:
```bash
python server_t1.py
```
Expected output:
```
Server listening on 127.0.0.1:12345
Waiting for connections...
```

### Step 2: Start the Client (in a new terminal)
Open another terminal and run:
```bash
python client_t1.py
```
Expected output:
```
Connected to server at 127.0.0.1:12345
Enter an expression (or 'END' to exit):
```

### Step 3: Enter Expressions
Type mathematical expressions and press Enter:
```
Enter an expression (or 'END' to exit): 10 + 5 * 2
Received from server: RESULT: 20
```

### Step 4: Terminate
Type `END` to close the connection:
```
Enter an expression (or 'END' to exit): END
Received from server: TERMINATING SERVER
Connection closed.
```

## Example Test Cases

| Expression | Expected Result | Notes |
|-----------|-----------------|-------|
| `5 + 3` | 8 | Basic addition |
| `10 - 4` | 6 | Basic subtraction |
| `6 * 7` | 42 | Basic multiplication |
| `20 / 4` | 5.0 | Basic division |
| `2 + 3 * 4` | 14 | Multiplication before addition (BODMAS) |
| `(2 + 3) * 4` | 20 | Parentheses have highest precedence |
| `10 % 3` | 1 | Modulo operation |
| `100 / 5 + 3 * 2` | 26 | Complex expression |

## Operator Precedence (BODMAS)
1. **Brackets** `()`
2. **Orders** `**` (exponentiation)
3. **Division** `/` and **Multiplication** `*` (left to right)
4. **Addition** `+` and **Subtraction** `-` (left to right)

## Error Handling
- **Invalid Expressions**: Server returns error message
- **Division by Zero**: Server returns error message
- **Syntax Errors**: Server validates and returns error message
- **Connection Loss**: Both client and server handle gracefully

## Network Analysis
- **Protocol**: TCP
- **Port**: 12345
- **Message Format**: Plain text (ASCII encoded)
- **Message Size**: Up to 1024 bytes per transmission
- **PCAP File**: `TASK_1.pcap` contains captured network traffic for this application

## Troubleshooting

### Issue: "Address already in use" error
**Solution**: Wait a few seconds before restarting the server or use a different port

### Issue: "Connection refused" error
**Solution**: Ensure server is running before starting the client

### Issue: Client receives no response
**Solution**: Check if both programs are using the same IP address and port (127.0.0.1:12345)

### Issue: Expression evaluation returns wrong result
**Solution**: Verify BODMAS rules are being followed; check expression syntax

## Learning Outcomes
- Understanding of socket programming in Python
- Client-server architecture fundamentals
- TCP/IP protocol implementation
- Expression evaluation with operator precedence
- Network communication handling

## Author
**CS24MTECH11006**

## Course
Network Protocols & Programming (TASK 1)

## License
This project is created for educational purposes.

## Additional Resources
- [Python Socket Documentation](https://docs.python.org/3/library/socket.html)
- [BODMAS Rules Explanation](https://www.mathsisfun.com/operation-order-bodmas.html)
- [TCP/IP Protocol Overview](https://en.wikipedia.org/wiki/Internet_protocol_suite)
