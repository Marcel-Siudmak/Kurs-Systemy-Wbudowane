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
    while True:
        while True:
            slowo = input("Podaj slowo lub wyjdz (q): ").upper()

            if slowo == "Q":
                return 0
            elif slowo.isalpha():
                break
            else:
                print("ZLE SLOWO! \n")

        morse = " ".join(MORSE_CODE_DICT[litera] for litera in slowo)

        print(morse)
        led = Pin(2, Pin.OUT)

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
