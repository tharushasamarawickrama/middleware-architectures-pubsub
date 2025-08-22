# Task 3: Topic-Based Publishers and Subscribers

## Overview
This task implements topic-based filtering where Publishers and Subscribers are associated with specific topics. Messages are only delivered to Subscribers who are interested in the same topic as the Publisher.

## Files
- `server.py` - Topic-based Pub/Sub server
- `client.py` - Client with topic specification

## Features
- Publishers publish messages on specific topics
- Subscribers only receive messages from topics they subscribe to
- Multiple topics can exist simultaneously
- Server tracks and displays topic statistics
- Messages are filtered and routed based on topics

## How to Run

### Step 1: Start the Server
```powershell
cd "c:\Users\tharu\Desktop\MIddleware2\task3"
python server.py 5000
```

### Step 2: Start Clients with Different Topics

**Terminal 2 - Publisher for SPORTS:**
```powershell
cd "c:\Users\tharu\Desktop\MIddleware2\task3"
python client.py localhost 5000 PUBLISHER SPORTS
```

**Terminal 3 - Subscriber for SPORTS:**
```powershell
cd "c:\Users\tharu\Desktop\MIddleware2\task3"
python client.py localhost 5000 SUBSCRIBER SPORTS
```

**Terminal 4 - Publisher for NEWS:**
```powershell
cd "c:\Users\tharu\Desktop\MIddleware2\task3"
python client.py localhost 5000 PUBLISHER NEWS
```

**Terminal 5 - Subscriber for NEWS:**
```powershell
cd "c:\Users\tharu\Desktop\MIddleware2\task3"
python client.py localhost 5000 SUBSCRIBER NEWS
```

**Terminal 6 - Subscriber for SPORTS:**
```powershell
cd "c:\Users\tharu\Desktop\MIddleware2\task3"
python client.py localhost 5000 SUBSCRIBER SPORTS
```

### Step 3: Test Topic-Based Communication
1. Send sports messages from SPORTS Publisher
2. Send news messages from NEWS Publisher
3. Verify SPORTS Subscribers only receive sports messages
4. Verify NEWS Subscribers only receive news messages

## Expected Behavior

**Server Output:**
```
[SERVER] Topic-based Pub/Sub Server started on port 5000
[SERVER] Waiting for client connections...
[SERVER] New client connected from ('127.0.0.1', 52341)
[SERVER] PUBLISHER client registered from ('127.0.0.1', 52341) for topic 'SPORTS'

[SERVER] === Current Server Status ===
[SERVER] Total clients - Publishers: 1, Subscribers: 0
[SERVER] Topics with Publishers:
[SERVER]   - SPORTS: 1 publisher(s)
[SERVER] ================================

[SERVER] New client connected from ('127.0.0.1', 52342)
[SERVER] SUBSCRIBER client registered from ('127.0.0.1', 52342) for topic 'SPORTS'

[SERVER] === Current Server Status ===
[SERVER] Total clients - Publishers: 1, Subscribers: 1
[SERVER] Topics with Publishers:
[SERVER]   - SPORTS: 1 publisher(s)
[SERVER] Topics with Subscribers:
[SERVER]   - SPORTS: 1 subscriber(s)
[SERVER] ================================

[SERVER] Message from PUBLISHER ('127.0.0.1', 52341) on topic 'SPORTS': Football match tonight!
[SERVER] Message broadcasted to 1 subscribers on topic 'SPORTS'
```

**SPORTS Publisher Terminal:**
```
[PUBLISHER] Connected to server at localhost:5000
[PUBLISHER] Topic: SPORTS
[PUBLISHER] You are now a PUBLISHER for topic 'SPORTS'
[PUBLISHER] Type messages to publish on 'SPORTS' (type 'terminate' to exit):
Football match tonight!
[PUBLISHER] Published to 'SPORTS': Football match tonight!
Basketball scores updated
[PUBLISHER] Published to 'SPORTS': Basketball scores updated
```

**SPORTS Subscriber Terminal:**
```
[SUBSCRIBER] Connected to server at localhost:5000
[SUBSCRIBER] Topic: SPORTS
[SUBSCRIBER] You are now a SUBSCRIBER for topic 'SPORTS'
[SUBSCRIBER] Listening for messages on topic 'SPORTS'...
[SUBSCRIBER] Type 'terminate' to exit or press Ctrl+C
[SUBSCRIBER] [TOPIC: SPORTS] [FROM: ('127.0.0.1', 52341)]: Football match tonight!
[SUBSCRIBER] [TOPIC: SPORTS] [FROM: ('127.0.0.1', 52341)]: Basketball scores updated
```

**NEWS Publisher Terminal:**
```
[PUBLISHER] Connected to server at localhost:5000
[PUBLISHER] Topic: NEWS
[PUBLISHER] You are now a PUBLISHER for topic 'NEWS'
[PUBLISHER] Type messages to publish on 'NEWS' (type 'terminate' to exit):
Breaking news: Election results
[PUBLISHER] Published to 'NEWS': Breaking news: Election results
Weather update for tomorrow
[PUBLISHER] Published to 'NEWS': Weather update for tomorrow
```

**NEWS Subscriber Terminal:**
```
[SUBSCRIBER] Connected to server at localhost:5000
[SUBSCRIBER] Topic: NEWS
[SUBSCRIBER] You are now a SUBSCRIBER for topic 'NEWS'
[SUBSCRIBER] Listening for messages on topic 'NEWS'...
[SUBSCRIBER] Type 'terminate' to exit or press Ctrl+C
[SUBSCRIBER] [TOPIC: NEWS] [FROM: ('127.0.0.1', 52343)]: Breaking news: Election results
[SUBSCRIBER] [TOPIC: NEWS] [FROM: ('127.0.0.1', 52343)]: Weather update for tomorrow
```

## Testing Scenarios

### Scenario 1: Topic Isolation
1. Start Publishers for SPORTS and NEWS
2. Start Subscribers for each topic
3. Verify messages are only delivered to matching topics

### Scenario 2: Multiple Subscribers per Topic
1. Start 1 Publisher for SPORTS
2. Start 3 Subscribers for SPORTS
3. Verify all SPORTS Subscribers receive the messages

### Scenario 3: Multiple Topics Simultaneously
1. Start Publishers for 3 different topics (SPORTS, NEWS, TECH)
2. Start Subscribers for different combinations of topics
3. Send messages on all topics simultaneously
4. Verify proper topic-based routing

### Scenario 4: Dynamic Topic Management
1. Start with SPORTS topic active
2. Add NEWS topic dynamically
3. Remove SPORTS clients
4. Verify server properly manages topic lifecycle

## Sample Topics to Test
- **SPORTS**: Football, Basketball, Tennis updates
- **NEWS**: Breaking news, Weather, Politics
- **TECH**: Software updates, Gadget reviews
- **FINANCE**: Stock prices, Market news
- **ENTERTAINMENT**: Movie releases, Celebrity news

## Video Recording Requirements
Record a screencast showing:
1. Starting the server
2. Starting multiple Publishers for different topics
3. Starting multiple Subscribers for different topics
4. Publishing messages on different topics
5. Demonstrating that messages are only delivered to subscribers of matching topics
6. Showing server status with topic information
7. Testing with at least 3 different topics simultaneously
