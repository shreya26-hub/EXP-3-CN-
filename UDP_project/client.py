import socket
import threading

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server_address = ("127.0.0.1", 12345)

name = input("Enter your name: ")

client.sendto("JOIN".encode(), server_address)

def receive_messages():
    while True:
        try:
            data, address = client.recvfrom(1024)
            print("\n", data.decode())
        except:
            break

thread = threading.Thread(target=receive_messages)
thread.daemon = True
thread.start()

print("Connected! Type your messages.")
print("Type EXIT to leave.")

while True:
    message = input()

    if message.upper() == "EXIT":
        client.sendto("EXIT".encode(), server_address)
        client.close()
        break

    full_message = name + ": " + message
    client.sendto(full_message.encode(), server_address)