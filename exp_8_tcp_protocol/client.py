import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to the local machine
client_socket.connect(("127.0.0.1", 5000))

file = open("sample.txt", "rb")

while True:
    data = file.read(1024)

    if not data:
        break

    client_socket.send(data)

file.close()
client_socket.close()

print("File sent successfully!")