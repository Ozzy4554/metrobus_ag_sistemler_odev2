import socket
import json
import time
import random

HOST  = "127.0.0.1"
PORT  = 7000

DURAK = "Küçükçekmece"   # <-- her terminalde burası farklı olacak

sock = socket.socket()
sock.connect((HOST, PORT))
print(f"[KAMERA] '{DURAK}' durağı izleniyor..\n")

while True:
    seviye = random.randint(0, 100)
    simge  = "KIRMIZI !!!" if seviye >= 60 else ("SARI !!" if seviye >= 40 else "YESIL !")
    print(f"[KAMERA] {simge} Kalabalık: %{seviye} -> merkeze gönderiliyor")

    veri = {"durak": DURAK, "seviye": seviye}
    sock.sendall((json.dumps(veri) + "\n").encode())

    time.sleep(4)