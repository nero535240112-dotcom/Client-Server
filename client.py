import socket
import threading

EMOJI_MAP = {
    ":smile:": "\U0001F600",  # 😀
    ":love:": "\U0001F60D",   # 😍
    ":cool:": "\U0001F60E",   # 😎
    ":fire:": "\U0001F525",   # 🔥
    ":ok:": "\U0001F44C",     # 👌
    ":sad:": "\U0001F622",    # 😢
    ":laugh:": "\U0001F602",  # 😂
}

def receive_messages(client_socket):
    while True:
        try:
            message = client_socket.recv(1024).decode('utf-8')
            if message == 'NICK':
                client_socket.send(nickname.encode('utf-8'))
            else:
                print(message)
        except:
            print("Koneksi terputus.")
            client_socket.close()
            break

def send_messages(client_socket):
    while True:
        message = input('')
        for code, emoji in EMOJI_MAP.items():
            message = message.replace(code, emoji)
        full_message = f"{nickname}: {message}"
        try:
            client_socket.send(full_message.encode('utf-8'))
        except:
            break

if __name__ == "__main__":
    nickname = input("Masukkan nickname Anda: ")
    
    target_ip = input("Masukkan IP Server (Coba 127.0.0.1 atau 127.0.0.2): ")
    port = 5555

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client.connect((target_ip, port))
    except Exception as e:
        print(f"Gagal connect ke {target_ip}: {e}")
        exit()

    # Mulai thread
    receive_thread = threading.Thread(target=receive_messages, args=(client,))
    receive_thread.start()

    send_messages(client)