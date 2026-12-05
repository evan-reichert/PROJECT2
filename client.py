import socket
import os

# I have gone with the TCP File Transfer Project
    # This means that the client is to ask for a file from the server
    # The server should then find the file and send it back to the client
    # Upon sending the file, the client should then receive it and save it locally

# Host and port numbers for the connection
HOST = "127.0.0.1"
PORT = 65432

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))

    # User enters the file path and then sends encoded file path to server
    file_path = input("Enter the desired file path: ")
    s.sendall(file_path.encode())

    # Save the received file locally as the client
    with open(file_path, "wb") as f:
        while True:
            # Read file bytes
            bytes_read = s.recv(4096)

            # Finish reading
            if not bytes_read:
                break

            # Write data from received file
            f.write(bytes_read)


s.close()
print(f"File received: {file_path}")
    
