from socket import *
import os

IP = '127.0.0.1'
PORT = 8000
ADDR = (IP, PORT)

listener = socket(AF_INET, SOCK_STREAM)
listener.bind(ADDR)
listener.listen(5)

print("server listening", ADDR)
dataSocket, addr = listener.accept()
print("connected by", addr)

BUFLEN = 1024

# 辅助函数：循环读取固定字节数
def recv_all(sock, length):
    buf = b''
    while len(buf) < length:
        chunk = sock.recv(length - len(buf))
        if not chunk:
            return buf
        buf += chunk
    return buf

while True:
    # 1) 先读 8 字节长度头
    header = recv_all(dataSocket, 8)
    if not header:
        break

    try:
        total_len = int(header.decode('utf-8'))
    except:
        print("Invalid header, closing")
        break

    # 2) 再读 body
    body = recv_all(dataSocket, total_len)
    if not body:
        break

    # 尝试 decode 文本
    try:
        text = body.decode('utf-8')
        print("[TEXT]", text)
        dataSocket.send(f"服务端收到: {text}".encode('utf-8'))
    except:
        # 不是 utf-8 文本，则保存二进制文件
        filename = f"recv_{len(os.listdir('.'))}"
        with open(filename, 'wb') as f:
            f.write(body)
        print(f"[FILE SAVED] {filename} ({total_len} bytes)")
        dataSocket.send(f"服务端收到文件 {filename}".encode('utf-8'))

dataSocket.close()
listener.close()
print("server closed")
