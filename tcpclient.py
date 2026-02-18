# tcp_client.py
import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(('192.168.0.109', 5000))  # Server 的 IP 與 Port

client_socket.send("你好，我是客戶端".encode())
data = client_socket.recv(1024).decode()
print(f"收到伺服器回覆: {data}")

client_socket.close()
