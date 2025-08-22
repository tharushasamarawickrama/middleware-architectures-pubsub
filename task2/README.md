# Task 2: Publishers and Subscribers

## Overview
This task extends the client-server implementation to handle multiple concurrent clients acting as either Publishers or Subscribers. Messages from Publishers are broadcast to all connected Subscribers.

## Files
- `server.py` - Multi-client server with Pub/Sub support
- `client.py` - Client that can act as Publisher or Subscriber

## Features
- Server handles multiple concurrent client connections
- Clients specify their role as PUBLISHER or SUBSCRIBER
- Publisher messages are broadcast to all Subscribers
- Publisher messages are NOT shown on other Publisher terminals
- Thread-based concurrent client handling

## How to Run

### Step 1: Start the Server
```powershell
cd "c:\Users\tharu\Desktop\MIddleware2\task2"
python server.py 5000
```

### Step 2: Start Multiple Clients

**Terminal 2 - Publisher 1:**
```powershell
cd "c:\Users\tharu\Desktop\MIddleware2\task2"
python client.py localhost 5000 PUBLISHER
```

**Terminal 3 - Subscriber 1:**
```powershell
cd "c:\Users\tharu\Desktop\MIddleware2\task2"
python client.py localhost 5000 SUBSCRIBER
```

**Terminal 4 - Subscriber 2:**
```powershell
cd "c:\Users\tharu\Desktop\MIddleware2\task2"
python client.py localhost 5000 SUBSCRIBER
```

**Terminal 5 - Publisher 2:**
```powershell
cd "c:\Users\tharu\Desktop\MIddleware2\task2"
python client.py localhost 5000 PUBLISHER
```

### Step 3: Test Communication
1. Type messages in Publisher terminals
2. Observe messages appearing only on Subscriber terminals
3. Publishers don't receive messages from other Publishers
4. All Subscribers receive messages from all Publishers

## Expected Behavior

**Server Output:**
```
[SERVER] Server started on port 5000
[SERVER] Waiting for client connections...
[SERVER] New client connected from ('127.0.0.1', 52341)
[SERVER] PUBLISHER client registered from ('127.0.0.1', 52341)
[SERVER] Current clients - Publishers: 1, Subscribers: 0
[SERVER] New client connected from ('127.0.0.1', 52342)
[SERVER] SUBSCRIBER client registered from ('127.0.0.1', 52342)
[SERVER] Current clients - Publishers: 1, Subscribers: 1
[SERVER] Message from PUBLISHER ('127.0.0.1', 52341): Hello Subscribers!
[SERVER] Message broadcasted to 1 subscribers
```

**Publisher Terminal:**
```
[PUBLISHER] Connected to server at localhost:5000
[PUBLISHER] You are now a PUBLISHER
[PUBLISHER] Type messages to publish (type 'terminate' to exit):
Hello Subscribers!
This is from Publisher 1
```

**Subscriber Terminal:**
```
[SUBSCRIBER] Connected to server at localhost:5000
[SUBSCRIBER] You are now a SUBSCRIBER
[SUBSCRIBER] Listening for messages from publishers...
[SUBSCRIBER] Press Ctrl+C to terminate
[SUBSCRIBER] [FROM PUBLISHER ('127.0.0.1', 52341)]: Hello Subscribers!
[SUBSCRIBER] [FROM PUBLISHER ('127.0.0.1', 52341)]: This is from Publisher 1
```

## Testing Scenarios

### Scenario 1: Basic Pub/Sub
1. Start 1 Publisher, 2 Subscribers
2. Publisher sends messages
3. Both Subscribers receive messages

### Scenario 2: Multiple Publishers
1. Start 2 Publishers, 2 Subscribers
2. Each Publisher sends different messages
3. All Subscribers receive all messages

### Scenario 3: Dynamic Connections
1. Start with 1 Publisher, 1 Subscriber
2. Add more Subscribers while Publisher is sending messages
3. New Subscribers should receive subsequent messages

## Video Recording Requirements
Record a screencast showing:
1. Starting the server
2. Starting multiple clients (mix of Publishers and Subscribers)
3. Publishing messages from different Publishers
4. Demonstrating that only Subscribers receive messages
5. Showing server status updates
