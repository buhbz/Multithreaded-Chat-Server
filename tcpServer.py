import socket
import sys
import threading

stop = False

def clientMsg(connfd):
    global stop
    while True:
        try:
            recieved = connfd.recv(1024)
            if not recieved:
                break

            msg = recieved.decode().strip().lower()
            print(f"\nreceieved: {msg}")

            if msg == "exit":
                print("exiting...")
                stop = True
                connfd.close()   # unblock other thread
                break

            if stop:
                break
        except:
            break

def serverMsg(connfd):
    global stop
    threading.Thread(target=clientMsg, args=(connfd,), daemon=True).start()

    while True:
        if stop:
            break

        try:
            buff = input("::")
            connfd.send(buff.encode())

            if buff.strip().lower() == "exit":
                stop = True
                connfd.close()
                break
        except:
            break


Host = ''
port = 8080

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR,1)
    sock.bind((Host, port))
except Exception as e:
    print(e)
    sys.exit()

print("\nSocket open")

sock.listen(1)
connfd, addr = sock.accept()

serverMsg(connfd)

connfd.close()
sock.close()