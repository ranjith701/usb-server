import socket
import threading

HOST = "0.0.0.0"
PORT = 6000

clients = {}   # { "ADMIN": socket, "USER": socket }

def handle_client(conn):
    role = conn.recv(1024).decode().strip()
    clients[role] = conn
    print(f"{role} connected")

    try:
        while True:
            data = conn.recv(4096)
            if not data:
                break

            # forward to other role
            for r, c in clients.items():
                if c != conn:
                    c.send(data)
    except:
        pass
    finally:
        conn.close()
        clients.pop(role, None)
        print(f"{role} disconnected")

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(10)

print("Cloud server running on port", PORT)

while True:
    conn, addr = server.accept()
    threading.Thread(target=handle_client, args=(conn,), daemon=True).start()
