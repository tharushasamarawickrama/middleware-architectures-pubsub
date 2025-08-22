#!/usr/bin/env python3
"""
Task 1: Basic Client-Server Application
Server implementation that listens for client connections and displays received messages.
"""

import socket
import sys

def start_server(port):
    """
    Start the server on the specified port
    """
    try:
        # Create a socket object
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # Allow socket reuse
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        
        # Bind the socket to localhost and the specified port
        server_socket.bind(('localhost', port))
        
        # Start listening for connections (max 1 connection for Task 1)
        server_socket.listen(1)
        
        print(f"[SERVER] Server started on port {port}")
        print(f"[SERVER] Waiting for client connection...")
        
        # Accept a client connection
        client_socket, client_address = server_socket.accept()
        print(f"[SERVER] Client connected from {client_address}")
        
        # Receive and display messages from client
        while True:
            try:
                # Receive data from client
                message = client_socket.recv(1024).decode('utf-8')
                
                if not message:
                    break
                
                if message.strip().lower() == 'terminate':
                    print(f"[SERVER] Client requested termination")
                    break
                
                print(f"[SERVER] Received from client: {message}")
                
            except ConnectionResetError:
                print(f"[SERVER] Client disconnected unexpectedly")
                break
            except Exception as e:
                print(f"[SERVER] Error: {e}")
                break
        
        # Close connections
        client_socket.close()
        server_socket.close()
        print(f"[SERVER] Server shutting down...")
        
    except Exception as e:
        print(f"[SERVER] Error starting server: {e}")
        sys.exit(1)

def main():
    """
    Main function to handle command line arguments and start server
    """
    if len(sys.argv) != 2:
        print("Usage: python server.py <PORT>")
        print("Example: python server.py 5000")
        sys.exit(1)
    
    try:
        port = int(sys.argv[1])
        if port < 1024 or port > 65535:
            raise ValueError("Port must be between 1024 and 65535")
        
        start_server(port)
        
    except ValueError as e:
        print(f"Error: Invalid port number - {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
