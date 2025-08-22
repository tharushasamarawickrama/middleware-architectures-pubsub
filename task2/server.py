#!/usr/bin/env python3
"""
Task 2: Publishers and Subscribers
Server implementation that handles multiple concurrent clients (Publishers and Subscribers).
"""

import socket
import sys
import threading

class PubSubServer:
    def __init__(self, port):
        self.port = port
        self.clients = {}  # {client_socket: {'type': 'PUBLISHER/SUBSCRIBER', 'address': address}}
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
            self.server_socket.listen(10)  # Allow up to 10 concurrent connections
            
            print(f"[SERVER] Server started on port {self.port}")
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
            # First message should contain client type (PUBLISHER or SUBSCRIBER)
            client_type_message = client_socket.recv(1024).decode('utf-8')
            client_type = client_type_message.strip().upper()
            
            if client_type not in ['PUBLISHER', 'SUBSCRIBER']:
                print(f"[SERVER] Invalid client type from {client_address}: {client_type}")
                client_socket.close()
                return
            
            # Store client information
            self.clients[client_socket] = {
                'type': client_type,
                'address': client_address
            }
            
            print(f"[SERVER] {client_type} client registered from {client_address}")
            self.print_client_status()
            
            # Handle messages from client
            while True:
                try:
                    message = client_socket.recv(1024).decode('utf-8')
                    
                    if not message:
                        break
                    
                    if message.strip().lower() == 'terminate':
                        print(f"[SERVER] {client_type} client {client_address} requested termination")
                        break
                    
                    # Only process messages from PUBLISHER clients
                    if client_type == 'PUBLISHER':
                        print(f"[SERVER] Message from PUBLISHER {client_address}: {message}")
                        self.broadcast_to_subscribers(message, client_address)
                    
                except ConnectionResetError:
                    print(f"[SERVER] {client_type} client {client_address} disconnected unexpectedly")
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
                print(f"[SERVER] {client_info['type']} client {client_info['address']} disconnected")
                del self.clients[client_socket]
                self.print_client_status()
            
            try:
                client_socket.close()
            except:
                pass
    
    def broadcast_to_subscribers(self, message, publisher_address):
        """
        Broadcast message from publisher to all subscribers
        """
        subscriber_count = 0
        disconnected_clients = []
        
        for client_socket, client_info in self.clients.items():
            if client_info['type'] == 'SUBSCRIBER':
                try:
                    # Send message to subscriber
                    formatted_message = f"[FROM PUBLISHER {publisher_address}]: {message}"
                    client_socket.send(formatted_message.encode('utf-8'))
                    subscriber_count += 1
                except:
                    # Mark client for removal if sending fails
                    disconnected_clients.append(client_socket)
        
        # Remove disconnected clients
        for client_socket in disconnected_clients:
            if client_socket in self.clients:
                del self.clients[client_socket]
        
        print(f"[SERVER] Message broadcasted to {subscriber_count} subscribers")
    
    def print_client_status(self):
        """
        Print current client status
        """
        publishers = sum(1 for client_info in self.clients.values() if client_info['type'] == 'PUBLISHER')
        subscribers = sum(1 for client_info in self.clients.values() if client_info['type'] == 'SUBSCRIBER')
        print(f"[SERVER] Current clients - Publishers: {publishers}, Subscribers: {subscribers}")
    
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
        
        server = PubSubServer(port)
        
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
