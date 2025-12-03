# server.py
import socket
import threading

HOST = '0.0.0.0'
PORT = 5555

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

# --- Perubahan Data Structure ---
# Kita ganti list biasa menjadi Dictionary untuk memisahkan room berdasarkan IP
# Format: { '127.0.0.1': [client1, client2], '127.0.0.2': [client3] }
rooms = {} 
# Format: { client_socket: 'Nickname' } untuk lookup nama lebih cepat
nicknames = {}

def broadcast(message, room_ip, sender_socket=None):
    """
    Hanya mengirim pesan ke klien yang ada di ROOM_IP yang sama.
    """
    if room_ip in rooms:
        for client in rooms[room_ip]:
            try:
                client.send(message)
            except:
                pass

def remove_client(client_socket, room_ip):
    if room_ip in rooms:
        if client_socket in rooms[room_ip]:
            rooms[room_ip].remove(client_socket)
    
    if client_socket in nicknames:
        del nicknames[client_socket]

def handle_client(client_socket, room_ip):
    while True:
        try:
            message = client_socket.recv(1024)
            if not message:
                raise Exception("Klien terputus")
            broadcast(message, room_ip)
        except:
            name = nicknames.get(client_socket, "Unknown")
            remove_client(client_socket, room_ip)
            client_socket.close()
            print(f"[SERVER] {name} keluar dari Room {room_ip}")
            broadcast(f"{name} telah keluar.".encode('utf-8'), room_ip)
            break

def receive_connections():
    print(f"[SERVER] Server berjalan. Menunggu koneksi di {HOST}:{PORT}...")
    while True:
        client_socket, address = server.accept()
        room_ip = client_socket.getsockname()[0]
        print(f"[SERVER] Koneksi masuk dari {address} menuju Room: {room_ip}")
        client_socket.send('NICK'.encode('utf-8'))
        nickname = client_socket.recv(1024).decode('utf-8')
        if room_ip not in rooms:
            rooms[room_ip] = []
        rooms[room_ip].append(client_socket)
        nicknames[client_socket] = nickname
        print(f"[SERVER] {nickname} bergabung ke Room {room_ip}")
        broadcast(f"{nickname} bergabung ke chat!".encode('utf-8'), room_ip)
        client_socket.send(f"Terhubung ke Room: {room_ip}".encode('utf-8'))
        thread = threading.Thread(target=handle_client, args=(client_socket, room_ip))
        thread.start()

if __name__ == "__main__":
    receive_connections()