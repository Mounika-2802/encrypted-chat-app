import socket
import threading
from crypto_utils import decrypt_message

clients = []
key = b'12345678901234567890123456789012'

def broadcast(message, sender):
    for client in clients:
        if client != sender:
            client.send(message)

def handle_client(client):
    while True:
        try:
            data = client.recv(1024)
            message = decrypt_message(key, data)

            print("Received:", message)

            with open("chat_log.txt", "a") as f:
                f.write(message + "\n")

            broadcast(data, client)

        except:
            clients.remove(client)
            client.close()
            break

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("0.0.0.0", 5555))
    server.listen()

    print("Server started...")

    while True:
        client, addr = server.accept()
        print("Connected:", addr)

        clients.append(client)
        threading.Thread(target=handle_client, args=(client,)).start()

start_server()