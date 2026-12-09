# Contador binário de 8 bits no 74HC595 — ESP32 (MicroPython)
# Projeto "caixa-preta" da aula 3.8. O código será explicado na aula 4.5.
from machine import Pin
import time

DADO  = Pin(23, Pin.OUT)   # DS   (dado serial)
CLOCK = Pin(18, Pin.OUT)   # SHCP (clock do registrador de deslocamento)
TRAVA = Pin(19, Pin.OUT)   # STCP (clock do registrador de saída / latch)
# Pico: use, por exemplo, GPIO0, GPIO1 e GPIO2

def envia(byte):
    TRAVA.value(0)
    for i in range(7, -1, -1):          # do bit mais significativo ao menos
        DADO.value((byte >> i) & 1)
        CLOCK.value(1)                  # borda de subida: o bit entra
        CLOCK.value(0)
    TRAVA.value(1)                      # borda de subida: os 8 bits aparecem nas saídas

contagem = 0
while True:
    envia(contagem)
    contagem = (contagem + 1) % 256
    time.sleep(0.5)
