import socket

# I have gone with the TCP File Transfer Project
    # This means that the client is to ask for a file from the server
    # The server should then find the file and send it back to the client
    # Upon sending the file, the client should then receive it and save it locally

# Host and port numbers for the connection
HOST = "127.0.0.1"
PORT = 65432

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print("The server is ready to receive")
    conn, addr = s.accept()
    with conn:
        print(f"Connected by {addr}")
        while True:
            file = conn.recv(1024)

            # Ensure file path has been received
            if not file:
                print(f"No file path was received")
                break

            # Ensure received file path is valid
            else: 
                try:
                    file = file.decode()
                    print(file)
                except UnicodeDecodeError:
                    conn.sendall(b"Invalid input, must be a valid file path value")
                    continue

            # Open the file in binary mode, and ensure the file path also exists
            try:
                with open(file, "rb") as f:
                    while True:
                        # Read file bytes and ensure at most buffer size
                        bytes_read = f.read(4096)

                        # Read the whole file, stop when done
                        if not bytes_read:
                            break

                        # Send the bytes to the client
                        conn.sendall(bytes_read)
                # Break out of the overarching while loop
                break
                        
            # Error handle if the file path doesn't exist
            except FileNotFoundError:
                conn.sendall(b"Invalid file path, does not exist")
                continue
