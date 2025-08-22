#!/usr/bin/env python3
"""
Task 1: Basic Client-Server Application
Client implementation that connects to server and sends messages.
"""

import socket
import sys

def start_client(server_ip, server_port):
    """
    Start the client and connect to the specified server
    """
    try:
        # Create a socket object
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # Connect to the server
        client_socket.connect((server_ip, server_port))
        print(f"[CLIENT] Connected to server at {server_ip}:{server_port}")
        print(f"[CLIENT] Type 'terminate' to disconnect and exit")
        print(f"[CLIENT] Start typing messages:")
        
        # Send messages to server
        while True:
            try:
                # Get user input
                message = input()
                
                if message.strip().lower() == 'terminate':
                    # Send terminate message to server
                    client_socket.send(message.encode('utf-8'))
                    print(f"[CLIENT] Disconnecting from server...")
                    break
                
                # Send message to server
                client_socket.send(message.encode('utf-8'))
                
            except KeyboardInterrupt:
                print(f"\n[CLIENT] Interrupted by user, disconnecting...")
                break
            except Exception as e:
                print(f"[CLIENT] Error sending message: {e}")
                break
        
        # Close connection
        client_socket.close()
        print(f"[CLIENT] Connection closed")
        
    except ConnectionRefusedError:
        print(f"[CLIENT] Error: Cannot connect to server at {server_ip}:{server_port}")
        print(f"[CLIENT] Make sure the server is running")
        sys.exit(1)
    except Exception as e:
        print(f"[CLIENT] Error: {e}")
        sys.exit(1)

def main():
    """
    Main function to handle command line arguments and start client
    """
    if len(sys.argv) != 3:
        print("Usage: python client.py <SERVER_IP> <SERVER_PORT>")
        print("Example: python client.py 192.168.10.2 5000")
        print("Example: python client.py localhost 5000")
        sys.exit(1)
    
    try:
        server_ip = sys.argv[1]
        server_port = int(sys.argv[2])
        
        if server_port < 1024 or server_port > 65535:
            raise ValueError("Port must be between 1024 and 65535")
        
        start_client(server_ip, server_port)
        
    except ValueError as e:
        print(f"Error: Invalid port number - {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
