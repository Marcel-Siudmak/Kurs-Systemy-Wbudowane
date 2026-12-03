import network
import socket
from machine import Pin
import time

MORSE_CODE_DICT = { 'A':'.-', 'B':'-...',
                    'C':'-.-.', 'D':'-..', 'E':'.',
                    'F':'..-.', 'G':'--.', 'H':'....',
                    'I':'..', 'J':'.---', 'K':'-.-',
                    'L':'.-..', 'M':'--', 'N':'-.',
                    'O':'---', 'P':'.--.', 'Q':'--.-',
                    'R':'.-.', 'S':'...', 'T':'-',
                    'U':'..-', 'V':'...-', 'W':'.--',
                    'X':'-..-', 'Y':'-.--', 'Z':'--..',
                   }

T = 0.3


def main():
    ap = network.WLAN(network.AP_IF)
    ap.active(True)
    ap.config(essid='Morse', password='maslo1234')
    while not ap.active():
        pass
    print('AP uruchomiony. IP:', ap.ifconfig()[0])
    led = Pin(2, Pin.OUT)
    led.on()

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(("0.0.0.0", 23))
    s.listen(1)
    print("czekam na połączenie Telnet...")


    while True:
        conn, addr = s.accept()
        print("połączono z", addr)
        
        while True:
            rozlaczono = False
            while True:
                conn.send(b"Podaj slowo lub wyjdz (q): ")
                dane = conn.recv(1024)
                if not dane:
                    rozlaczono = True
                    break

                try:
                    slowo = dane.decode('utf-8').strip().upper()
                except UnicodeError:
                    continue

                if not slowo:
                    continue

                if slowo == "Q":
                    conn.send(b"Zamykanie sesji...\r\n")
                    rozlaczono = True
                    break
                elif all(litera in MORSE_CODE_DICT for litera in slowo):
                    break
                else:
                    conn.send(b"ZLE SLOWO!\r\n")

            if rozlaczono:
                conn.close()
                break

            morse = " ".join(MORSE_CODE_DICT[litera] for litera in slowo)

            conn.send((morse +"\r\n").encode('utf-8'))

            for i in morse:
                if i == ".":
                    led.off()
                    time.sleep(T)
                elif i == "-":
                    led.off()
                    time.sleep(3*T) 
                else:
                    time.sleep(2*T)
                led.on()
                time.sleep(T)
main()

