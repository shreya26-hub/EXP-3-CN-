import socket

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server.bind(("127.0.0.1", 12345))

clients = set()

print("UDP Server Started")
print("Waiting for clients...")

while True:
    data, address = server.recvfrom(1024)
    message = data.decode()

    if message == "JOIN":
        clients.add(address)
        print(address, "joined the chat")
        server.sendto("Connected to server".encode(), address)

    elif message == "EXIT":
        clients.discard(address)
        print(address, "left the chat")

    else:
        print("Message received:", message)

        for client in clients:
            if client != address:
                server.sendto(message.encode(), client)