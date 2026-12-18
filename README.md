# UDP Client-Server Communication Using Python

## 📌 Project Overview

This project demonstrates connectionless communication between two clients and one server using UDP (User Datagram Protocol) sockets in Python.

The server receives messages from clients and forwards them to the other connected client. This project simulates real-time communication applications such as online chat and gaming.

## 🎯 Aim

To develop a connectionless client-server application using UDP sockets to exchange messages between clients and servers.

## 🛠️ Technologies Used

- Python 3
- UDP (User Datagram Protocol)
- Socket Programming
- Threading
- Visual Studio Code

## 🏗️ Project Architecture

The application consists of:

- **One UDP Server:** Receives and forwards messages.
- **Client 1:** Sends and receives messages.
- **Client 2:** Sends and receives messages.

Both clients communicate through the UDP server.

## 📂 Project Structure

```text
UDP_Project/
│
├── server.py
├── client.py
├── README.md
│
└── screenshots/
    ├── 01_project_structure.png
    ├── 02_server_running.png
    ├── 03_client1.png
    ├── 04_client2.png
    └── 05_communication.png
```

## ⚙️ Features

- Connectionless communication using UDP.
- Communication between two clients through one server.
- Real-time message exchange.
- Message forwarding between clients.
- Multiple client support.
- Client exit functionality.

## 💻 Requirements

- Python 3 installed.
- VS Code or any Python editor.
- Windows Command Prompt.

**Note:** The socket and threading modules are built into Python. No external packages are required.

## 🚀 How to Run the Project

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Folder

```bash
cd UDP_Project
```

### Step 3: Start the UDP Server

Open the first terminal and execute:

```bash
python server.py
```

### Step 4: Start Client 1

Open the second terminal and execute:

```bash
python client.py
```

Enter the first username.

### Step 5: Start Client 2

Open the third terminal and execute:

```bash
python client.py
```

Enter the second username.

### Step 6: Exchange Messages

Send messages from either client. The server forwards messages to the other client.

Type `EXIT` to leave the chat.

## 🌐 Network Configuration

| Parameter | Value |
|---|---|
| Protocol | UDP |
| IP Address | 127.0.0.1 |
| Port Number | 12345 |
| Socket Type | SOCK_DGRAM |
| Address Family | AF_INET |
| Number of Servers | 1 |
| Number of Clients | 2 |

## 📸 Screenshots

Execution screenshots are available in the `screenshots` folder.

They demonstrate:
- Project structure.
- Server execution.
- Client 1 execution.
- Client 2 execution.
- Successful message exchange.

## 📚 Concepts Learned

- UDP protocol and connectionless communication.
- Socket programming in Python.
- Client-server architecture.
- IP addressing and port numbers.
- Sending and receiving messages using sockets.
- Multithreading.

## ⚠️ Limitations

UDP does not guarantee message delivery, message ordering, or duplicate protection. This project demonstrates basic communication without implementing additional reliability mechanisms.

## 🏁 Conclusion

Successfully developed and executed a UDP-based client-server communication application using Python sockets. Two clients can exchange messages through one server, demonstrating the working of connectionless communication.

## 👩‍💻 Academic Information

**Subject:** Computer Networks  
**Practical:** Session 3
