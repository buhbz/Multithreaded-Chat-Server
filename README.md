## Multithreaded-Chat-Server
A multithreaded TCP client-server chat application built using Python sockets.

# Features

TCP socket communication

* Concurrent message handling using threads

* Two-way messaging between client and server

* Graceful exit using "exit" command

# Requirements

Python 3.x

No external libraries required

# How to Run
``` Start the Server
python server.py
```
``` Start the Client (in another terminal)
python client.py
```
# Usage

Type messages in either terminal to send them.

Type exit to close the connection and terminate both programs.

# Files

* tcpServer.py – TCP server implementation

* tcpClient.py – TCP client implementation
