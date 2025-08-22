#!/usr/bin/env python3
"""
Task 3: Publishers and Subscribers with Topic-Based Filtering
Client implementation that can act as either PUBLISHER or SUBSCRIBER for specific topics.
"""

import socket
import sys
import threading

class TopicBasedPubSubClient:
    def __init__(self, server_ip, server_port, client_type, topic):
        self.server_ip = server_ip
        self.server_port = server_port
        self.client_type = client_type.upper()
        self.topic = topic.upper()
        self.client_socket = None
        self.running = True
        
    def start_client(self):
        """
        Start the client and connect to server
        """
        try:
            # Create socket and connect
            self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.client_socket.connect((self.server_ip, self.server_port))
            
            print(f"[{self.client_type}] Connected to server at {self.server_ip}:{self.server_port}")
            print(f"[{self.client_type}] Topic: {self.topic}")
            
            # Send client type and topic to server
            client_info = f"{self.client_type}:{self.topic}"
            self.client_socket.send(client_info.encode('utf-8'))
            
            if self.client_type == 'PUBLISHER':
                self.run_publisher()
            elif self.client_type == 'SUBSCRIBER':
                self.run_subscriber()
                
        except ConnectionRefusedError:
            print(f"[{self.client_type}] Error: Cannot connect to server")
            sys.exit(1)
        except Exception as e:
            print(f"[{self.client_type}] Error: {e}")
            sys.exit(1)
    
    def run_publisher(self):
        """
        Run as publisher - send messages to server on specific topic
        """
        print(f"[PUBLISHER] You are now a PUBLISHER for topic '{self.topic}'")
        print(f"[PUBLISHER] Type messages to publish on '{self.topic}' (type 'terminate' to exit):")
        
        try:
            while self.running:
                message = input()
                
                if message.strip().lower() == 'terminate':
                    self.client_socket.send(message.encode('utf-8'))
                    print(f"[PUBLISHER] Disconnecting...")
                    break
                
                # Send message to server
                self.client_socket.send(message.encode('utf-8'))
                print(f"[PUBLISHER] Published to '{self.topic}': {message}")
                
        except KeyboardInterrupt:
            print(f"\n[PUBLISHER] Interrupted by user")
        except Exception as e:
            print(f"[PUBLISHER] Error: {e}")
        finally:
            self.cleanup()
    
    def run_subscriber(self):
        """
        Run as subscriber - receive messages from server for specific topic
        """
        print(f"[SUBSCRIBER] You are now a SUBSCRIBER for topic '{self.topic}'")
        print(f"[SUBSCRIBER] Listening for messages on topic '{self.topic}'...")
        print(f"[SUBSCRIBER] Type 'terminate' to exit or press Ctrl+C")
        
        # Start a thread to handle user input for termination
        input_thread = threading.Thread(target=self.handle_subscriber_input)
        input_thread.daemon = True
        input_thread.start()
        
        try:
            while self.running:
                try:
                    message = self.client_socket.recv(1024).decode('utf-8')
                    if not message:
                        break
                    print(f"[SUBSCRIBER] {message}")
                except socket.timeout:
                    continue
                except Exception as e:
                    if self.running:
                        print(f"[SUBSCRIBER] Error receiving message: {e}")
                    break
                    
        except KeyboardInterrupt:
            print(f"\n[SUBSCRIBER] Interrupted by user")
        finally:
            self.cleanup()
    
    def handle_subscriber_input(self):
        """
        Handle input for subscriber (for termination)
        """
        try:
            while self.running:
                user_input = input()
                if user_input.strip().lower() == 'terminate':
                    print(f"[SUBSCRIBER] Termination requested")
                    self.running = False
                    try:
                        self.client_socket.send(user_input.encode('utf-8'))
                    except:
                        pass
                    break
        except:
            pass
    
    def cleanup(self):
        """
        Clean up resources
        """
        self.running = False
        if self.client_socket:
            try:
                self.client_socket.close()
            except:
                pass
        print(f"[{self.client_type}] Connection closed")

def main():
    """
    Main function
    """
    if len(sys.argv) != 5:
        print("Usage: python client.py <SERVER_IP> <SERVER_PORT> <CLIENT_TYPE> <TOPIC>")
        print("Example: python client.py 192.168.10.2 5000 PUBLISHER TOPIC_A")
        print("Example: python client.py localhost 5000 SUBSCRIBER TOPIC_A")
        print("Example: python client.py localhost 5000 PUBLISHER SPORTS")
        print("Example: python client.py localhost 5000 SUBSCRIBER NEWS")
        sys.exit(1)
    
    try:
        server_ip = sys.argv[1]
        server_port = int(sys.argv[2])
        client_type = sys.argv[3].upper()
        topic = sys.argv[4]
        
        if server_port < 1024 or server_port > 65535:
            raise ValueError("Port must be between 1024 and 65535")
        
        if client_type not in ['PUBLISHER', 'SUBSCRIBER']:
            raise ValueError("Client type must be PUBLISHER or SUBSCRIBER")
        
        if not topic.strip():
            raise ValueError("Topic cannot be empty")
        
        client = TopicBasedPubSubClient(server_ip, server_port, client_type, topic)
        client.start_client()
        
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
