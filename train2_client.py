from socket import *
import os

IP = '127.0.0.1'
SERVER_PORT = 8000
ADDR = (IP, SERVER_PORT)

dataSocket = socket(AF_INET, SOCK_STREAM)
dataSocket.connect(ADDR)

def send_msg(sock, data_bytes):
    header = f"{len(data_bytes):08}".encode('utf-8')
    sock.sendall(header + data_bytes)

while True:
    toSend = input('>>> ')
    if toSend == 'exit':
        break

    # 发送文件指令: file:filename
    if toSend.startswith("file:"):
        file_path = toSend.split("file:")[1].strip()
        if not os.path.exists(file_path):
            print("文件不存在")
            continue

        with open(file_path, 'rb') as f:
            content = f.read()
        send_msg(dataSocket, content)
    else:
        # 发送文本
        send_msg(dataSocket, toSend.encode('utf-8'))

    recved = dataSocket.recv(1024)
    if not recved:
        break
    print(recved.decode())

dataSocket.close()
print("client closed")
