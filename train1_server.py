"""
python实现socket
在本地启用一个服务器和客户端实现简单通信
客户端可以服务器传字符串图片视频等
服务器可以将这些存下来
"""
from socket import *
IP = '127.0.0.1'
PORT = 8000
BUFLEN = 1024
ADDR = (IP, PORT)

listener = socket(AF_INET, SOCK_STREAM)
listener.bind(ADDR)

listener.listen(5)

dataSocket, addr = listener.accept()

while True:
    data = dataSocket.recv(BUFLEN)
    if not data:
        break

    info = data.decode()
    print(info)
    dataSocket.send(f'服务端接受到信息{info}'.encode())

dataSocket.close()
listener.close()
