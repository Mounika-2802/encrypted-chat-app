import socket
import threading
from crypto_utils import encrypt_message, decrypt_message

key = b'12345678901234567890123456789012'

def receive_messages(client):
    while True:
        try:
            data = client.recv(1024)
            message = decrypt_message(key, data)
            print("\nOther:", message)
        except:
            print("Disconnected")
            client.close()
            break

def send_messages(client):
    while True:
        msg = input()
        encrypted = encrypt_message(key, msg)
        client.send(encrypted)

def start_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(("127.0.0.1", 5555))

    threading.Thread(target=receive_messages, args=(client,)).start()
    send_messages(client)

start_client()