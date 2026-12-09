# Projeto Wokwi — contador no 74HC595 (caixa-preta)

Usado na **aula 3.8**. O aluno só aperta ▶ e observa. O código é aberto na **aula 4.5**.

| Ligação | ESP32 | 74HC595 |
|---|---|---|
| Dado | GPIO23 | DS (14) |
| Clock de deslocamento | GPIO18 | SHCP (11) |
| Trava (latch) | GPIO19 | STCP (12) |
| Alimentação | 3V3 | VCC e MR |
| Terra | GND | GND e OE |

Saídas Q0 a Q7 → 8 LEDs (Q0 = bit de menor peso, à direita).

> ⚠️ **Validar antes de publicar:** este `diagram.json` foi gerado automaticamente. Montar no Wokwi, conferir as ligações e então registrar o link do projeto em `assets/wokwi-links.md` e na aula 3.8.
