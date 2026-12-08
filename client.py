import socket
from pathlib import Path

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

    # User enters the save directory
    save_directory = input("Enter the directory for saving the file: ")

    # Send the requested file path to the server
    s.sendall(file_path.encode())

    # Ensure that we aren't writing to the original file path
    start = 1
    save_to = f"test{start}.txt"
    full_path = Path(save_directory + "/" + save_to)
    while full_path.exists():
        start += 1
        save_to = f"test{start}.txt"
        full_path = Path(save_directory + "/" + save_to)

    # Print the path
    print(f"\nFile is being saved to: {full_path}\n")

    # Save the received file locally as the client
    with open(full_path, "wb") as f:
        while True:
            # Read file bytes
            bytes_read = s.recv(4096)

            # Finish reading
            if not bytes_read:
                break

            # Write data from received file
            f.write(bytes_read)

# Close the connection and display the file path that was received
s.close()
print(f"File received: {file_path}")
    
