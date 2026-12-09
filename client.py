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
    while True: 
        # User enters the file path (without the file name) and then sends encoded file path to server
        file_path_incomplete = input("Enter the desired file path (minus the file name): ")

        # User enters the file name
        file_name = input("Enter the file name: ")

        # Combine to get the full file path
        file_path = file_path_incomplete + "/" + file_name

        # Hardcoded save directory
        save_directory = "/Users/evanreichert/Desktop/CNDC/PROJECT2/tests"

        # Send the requested file path to the server
        print(f"Sending the request for {file_path} to the server...")
        s.sendall(file_path.encode())

        # Ensure that we aren't writing to the original file path
        start = 1
        save_to_split = file_name.split(".")

        # Split on the period and ensure we can increment after the first list index. This is how we can save any file type, not just .txt files
        for i in save_to_split:
            save_to = save_to_split[0] + str(start) + "." + save_to_split[1]

        # Now we loop through and check if the path already exists
        full_path = Path(save_directory + "/" + save_to)
        while full_path.exists():
            start += 1
            save_to = save_to_split[0] + str(start) + "." + save_to_split[1]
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

                # Check to see if an error was raised by the server
                if b"Invalid" in bytes_read:
                    print(bytes_read.decode())
                    break

                # Write data from received file
                f.write(bytes_read)

        # Check to see if an error was raised by the server
        if b"Invalid" in bytes_read:
            continue

        # Close the connection and display the file path that was received
        s.close()
        print(f"File received: {file_path}")
        break
