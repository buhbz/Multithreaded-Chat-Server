import socket
import sys
import threading

stop = False

def read(sock):
    global stop
    while True:
        try:
            incoming = sock.recv(1024)
            if not incoming:
                break

            msg = incoming.decode().strip()
            print(f"\nfrom server: {msg}")

            if msg.lower() == "exit":
                stop = True
                sock.close()
                break

            if stop:
                break
        except:
            break

def talk(sock):
    global stop
    threading.Thread(target=read, args=(sock,), daemon=True).start()

    while True:
        if stop:
            break

        try:
            msg = input("Enter String: ")
            sock.send(msg.encode())

            if msg.strip().lower() == "exit":
                stop = True
                sock.close()
                break
        except:
            break


host = "localhost"
port = 8080

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
print("connecting to server")

try:
    sock.connect((host, port))
except socket.error as err:
    print(err)
    sys.exit()

talk(sock)

sock.close()