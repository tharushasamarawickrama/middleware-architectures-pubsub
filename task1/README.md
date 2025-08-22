# Task 1: Basic Client-Server Application

## Overview
This task implements a basic client-server socket application where a client connects to a server and sends messages that are displayed on the server terminal.

## Files
- `server.py` - Server application
- `client.py` - Client application

## Features
- Server listens on a specified port
- Client connects to server using IP and port
- Messages typed on client are displayed on server
- Client terminates when "terminate" is typed

## How to Run

### Step 1: Start the Server
Open a terminal and run:
```powershell
cd "c:\Users\tharu\Desktop\MIddleware2\task1"
python server.py 5000
```

### Step 2: Start the Client
Open another terminal and run:
```powershell
cd "c:\Users\tharu\Desktop\MIddleware2\task1"
python client.py localhost 5000
```

### Step 3: Test Communication
1. Type messages in the client terminal
2. Observe messages appearing on the server terminal
3. Type "terminate" to close the client connection

## Expected Output

**Server Terminal:**
```
[SERVER] Server started on port 5000
[SERVER] Waiting for client connection...
[SERVER] Client connected from ('127.0.0.1', 52341)
[SERVER] Received from client: Hello Server!
[SERVER] Received from client: This is a test message
[SERVER] Client requested termination
[SERVER] Server shutting down...
```

**Client Terminal:**
```
[CLIENT] Connected to server at localhost:5000
[CLIENT] Type 'terminate' to disconnect and exit
[CLIENT] Start typing messages:
Hello Server!
This is a test message
terminate
[CLIENT] Disconnecting from server...
[CLIENT] Connection closed
```

## Video Recording Requirements
Record a screencast showing:
1. Starting the server
2. Starting the client
3. Typing messages on client and seeing them on server
4. Terminating the client properly
