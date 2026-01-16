"""
python实现socket
在本地启用一个服务器和客户端实现简单通信
客户端可以服务器传字符串图片视频等
服务器可以将这些存下来
"""
from socket import *
IP = '127.0.0.1'
SERVER_PORT = 8000
BUFLEN = 1024
ADDR = (IP, SERVER_PORT)

dataSocket = socket(AF_INET, SOCK_STREAM)
dataSocket.connect(ADDR)

while True:
    toSend = input('>>>')
    if toSend == 'exit':
        break
    dataSocket.send(toSend.encode())
    recved = dataSocket.recv(BUFLEN)
    if not recved:
        break
    print(recved.decode())

dataSocket.close()