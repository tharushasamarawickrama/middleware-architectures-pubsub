#!/usr/bin/env python3
"""
Task 3: Publishers and Subscribers with Topic-Based Filtering
Server implementation that handles topic-based message routing.
"""

import socket
import sys
import threading
from collections import defaultdict

class TopicBasedPubSubServer:
    def __init__(self, port):
        self.port = port
        self.clients = {}  # {client_socket: {'type': 'PUBLISHER/SUBSCRIBER', 'topic': 'topic_name', 'address': address}}
        self.topic_subscribers = defaultdict(list)  # {topic: [subscriber_sockets]}
        self.topic_publishers = defaultdict(list)   # {topic: [publisher_sockets]}
        self.server_socket = None
        self.running = True
        
    def start_server(self):
        """
        Start the server and listen for connections
        """
        try:
            # Create socket
            self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            
            # Bind and listen
            self.server_socket.bind(('localhost', self.port))
            self.server_socket.listen(20)  # Allow up to 20 concurrent connections
            
            print(f"[SERVER] Topic-based Pub/Sub Server started on port {self.port}")
            print(f"[SERVER] Waiting for client connections...")
            
            # Accept connections continuously
            while self.running:
                try:
                    client_socket, client_address = self.server_socket.accept()
                    print(f"[SERVER] New client connected from {client_address}")
                    
                    # Start a new thread to handle this client
                    client_thread = threading.Thread(
                        target=self.handle_client,
                        args=(client_socket, client_address)
                    )
                    client_thread.daemon = True
                    client_thread.start()
                    
                except socket.error:
                    if self.running:
                        print(f"[SERVER] Error accepting connection")
                    break
                    
        except Exception as e:
            print(f"[SERVER] Error starting server: {e}")
            
    def handle_client(self, client_socket, client_address):
        """
        Handle individual client connection
        """
        try:
            # First message should contain client type and topic (TYPE:TOPIC)
            client_info_message = client_socket.recv(1024).decode('utf-8')
            
            try:
                client_type, topic = client_info_message.strip().split(':', 1)
                client_type = client_type.upper()
                topic = topic.upper()
            except ValueError:
                print(f"[SERVER] Invalid client info format from {client_address}: {client_info_message}")
                client_socket.close()
                return
            
            if client_type not in ['PUBLISHER', 'SUBSCRIBER']:
                print(f"[SERVER] Invalid client type from {client_address}: {client_type}")
                client_socket.close()
                return
            
            # Store client information
            self.clients[client_socket] = {
                'type': client_type,
                'topic': topic,
                'address': client_address
            }
            
            # Add to appropriate topic list
            if client_type == 'PUBLISHER':
                self.topic_publishers[topic].append(client_socket)
            else:  # SUBSCRIBER
                self.topic_subscribers[topic].append(client_socket)
            
            print(f"[SERVER] {client_type} client registered from {client_address} for topic '{topic}'")
            self.print_server_status()
            
            # Handle messages from client
            while True:
                try:
                    message = client_socket.recv(1024).decode('utf-8')
                    
                    if not message:
                        break
                    
                    if message.strip().lower() == 'terminate':
                        print(f"[SERVER] {client_type} client {client_address} (topic: {topic}) requested termination")
                        break
                    
                    # Only process messages from PUBLISHER clients
                    if client_type == 'PUBLISHER':
                        print(f"[SERVER] Message from PUBLISHER {client_address} on topic '{topic}': {message}")
                        self.broadcast_to_topic_subscribers(message, topic, client_address)
                    
                except ConnectionResetError:
                    print(f"[SERVER] {client_type} client {client_address} (topic: {topic}) disconnected unexpectedly")
                    break
                except Exception as e:
                    print(f"[SERVER] Error handling {client_type} client {client_address}: {e}")
                    break
            
        except Exception as e:
            print(f"[SERVER] Error in client handler: {e}")
        finally:
            # Clean up client
            if client_socket in self.clients:
                client_info = self.clients[client_socket]
                client_type = client_info['type']
                topic = client_info['topic']
                
                print(f"[SERVER] {client_type} client {client_info['address']} (topic: {topic}) disconnected")
                
                # Remove from topic lists
                if client_type == 'PUBLISHER' and client_socket in self.topic_publishers[topic]:
                    self.topic_publishers[topic].remove(client_socket)
                    if not self.topic_publishers[topic]:  # Remove empty topic list
                        del self.topic_publishers[topic]
                elif client_type == 'SUBSCRIBER' and client_socket in self.topic_subscribers[topic]:
                    self.topic_subscribers[topic].remove(client_socket)
                    if not self.topic_subscribers[topic]:  # Remove empty topic list
                        del self.topic_subscribers[topic]
                
                del self.clients[client_socket]
                self.print_server_status()
            
            try:
                client_socket.close()
            except:
                pass
    
    def broadcast_to_topic_subscribers(self, message, topic, publisher_address):
        """
        Broadcast message from publisher to subscribers of the same topic
        """
        if topic not in self.topic_subscribers:
            print(f"[SERVER] No subscribers found for topic '{topic}'")
            return
        
        subscriber_count = 0
        disconnected_clients = []
        
        for subscriber_socket in self.topic_subscribers[topic]:
            try:
                # Send message to subscriber
                formatted_message = f"[TOPIC: {topic}] [FROM: {publisher_address}]: {message}"
                subscriber_socket.send(formatted_message.encode('utf-8'))
                subscriber_count += 1
            except:
                # Mark client for removal if sending fails
                disconnected_clients.append(subscriber_socket)
        
        # Remove disconnected clients
        for client_socket in disconnected_clients:
            if client_socket in self.clients:
                client_info = self.clients[client_socket]
                if client_socket in self.topic_subscribers[client_info['topic']]:
                    self.topic_subscribers[client_info['topic']].remove(client_socket)
                del self.clients[client_socket]
        
        print(f"[SERVER] Message broadcasted to {subscriber_count} subscribers on topic '{topic}'")
    
    def print_server_status(self):
        """
        Print current server status with topic information
        """
        print(f"\n[SERVER] === Current Server Status ===")
        
        # Count clients by type
        publishers = sum(1 for client_info in self.clients.values() if client_info['type'] == 'PUBLISHER')
        subscribers = sum(1 for client_info in self.clients.values() if client_info['type'] == 'SUBSCRIBER')
        
        print(f"[SERVER] Total clients - Publishers: {publishers}, Subscribers: {subscribers}")
        
        # Show topics with publishers
        if self.topic_publishers:
            print(f"[SERVER] Topics with Publishers:")
            for topic, publishers_list in self.topic_publishers.items():
                print(f"[SERVER]   - {topic}: {len(publishers_list)} publisher(s)")
        
        # Show topics with subscribers
        if self.topic_subscribers:
            print(f"[SERVER] Topics with Subscribers:")
            for topic, subscribers_list in self.topic_subscribers.items():
                print(f"[SERVER]   - {topic}: {len(subscribers_list)} subscriber(s)")
        
        print(f"[SERVER] ================================\n")
    
    def shutdown(self):
        """
        Shutdown the server
        """
        self.running = False
        if self.server_socket:
            self.server_socket.close()
        print(f"[SERVER] Server shutting down...")

def main():
    """
    Main function
    """
    if len(sys.argv) != 2:
        print("Usage: python server.py <PORT>")
        print("Example: python server.py 5000")
        sys.exit(1)
    
    try:
        port = int(sys.argv[1])
        if port < 1024 or port > 65535:
            raise ValueError("Port must be between 1024 and 65535")
        
        server = TopicBasedPubSubServer(port)
        
        try:
            server.start_server()
        except KeyboardInterrupt:
            print("\n[SERVER] Interrupted by user")
        finally:
            server.shutdown()
            
    except ValueError as e:
        print(f"Error: Invalid port number - {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
