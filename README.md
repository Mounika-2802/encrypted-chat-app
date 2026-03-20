# 🔐 Encrypted Chat Application (AES + TCP)

## 📌 Overview

This project implements a secure multi-client chat system using:

* TCP socket programming
* AES encryption (CBC mode)
* Multithreading for concurrency

## ⚙️ Features

* End-to-end encrypted messaging
* Multiple client support
* Random IV for each message
* Message logging on server

## 🛠️ Technologies Used

* Python
* Socket Programming
* Cryptography Library

## 🚀 How to Run

### 1. Install dependencies

pip install -r requirements.txt

### 2. Start server

python server.py

### 3. Run client (multiple terminals)

python client.py

## 🔐 Security Implementation

* AES-256 encryption
* CBC mode with PKCS7 padding
* Random IV per message
* Pre-shared symmetric key

## 📂 Project Structure

encrypted-chat-app/

│

├── server.py

├── client.py

├── crypto_utils.py

├── requirements.txt

├── README.md

└── chat_log.txt

* server.py → Handles connections
* client.py → Sends/receives messages
* crypto_utils.py → Encryption logic

👉 Note:

“The chat_log.txt file is automatically generated during runtime if not present.”

## 📌 Future Improvements

* GUI interface
* Diffie-Hellman key exchange
* SSL/TLS support
