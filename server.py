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
        file = conn.recv(1024)

        # Ensure file path has been received
        if not file:
            print(f"No file path was received")

        # Ensure received file path is a string
        else: 
            try:
                file = file.decode()
                print(file)
            except ValueError:
                conn.sendall(b"Invalid input, must be a string file path value")