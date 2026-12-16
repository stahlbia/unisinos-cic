# Sensores, atuadores e interfaces IoT

Como um dispositivo de IoT sente e age sobre o mundo físico.

## Todo dispositivo de IoT tem três blocos

1. **Sensor:** capta uma grandeza física do ambiente.
2. **Microcontrolador:** processa a informação recebida.
3. **Atuador:** produz uma resposta no mundo real.

## Sensores: convertendo o mundo físico em sinal elétrico

Temperatura, luminosidade, umidade, presença, distância, aceleração — cada grandeza tem um sensor próprio.

- **DHT22:** temperatura e umidade do ar
- **HC-SR04:** distância por ultrassom
- **LDR:** luminosidade do ambiente

## Atuadores: transformando comando em ação

O caminho inverso do sensor — recebem um sinal elétrico e produzem uma ação física no mundo.

- Relé
- Motor
- LED

## Como o microcontrolador conversa com sensores e atuadores

- **GPIO:** um pino, um bit — ligado ou desligado
- **UART:** dois fios, comunicação assíncrona
- **SPI:** síncrono e rápido, com clock
- **I2C:** muitos dispositivos, dois fios
- **ADC:** sinal contínuo, entrada analógica

## GPIO

General Purpose Input/Output. Um pino GPIO é entrada ou saída digital — só entende dois estados: ligado ou desligado, um ou zero.

Um botão informa se está pressionado. Um LED pode ser aceso ou apagado. Mas só carrega informação binária — para dados mais complexos, precisamos de protocolos seriais.

Diagrama: microcontrolador ligado a um LED por 1 fio digital (HIGH = 1, LOW = 0).

## UART

Universal Asynchronous Receiver-Transmitter. Dois fios — TX (transmite) e RX (recebe) — sem sinal de clock compartilhado. Por isso, "assíncrono".

Usado para conectar módulos GPS, Bluetooth, ou para depurar programas via monitor serial.

Diagrama: microcontrolador (TX/RX) ligado a módulo GPS/BT — assíncrono, sem clock compartilhado.

## SPI

Serial Peripheral Interface. Síncrono: clock compartilhado, linhas separadas de dados (MOSI/MISO) e uma linha de seleção — Chip Select.

Muito mais rápido que o UART. Ideal para acelerômetros, cartão SD e telas de exibição.

Diagrama: microcontrolador ligado a acelerômetro/cartão SD pelas linhas SCLK, MOSI, MISO e CS — 1 linha de Chip Select por dispositivo.

## I2C

Inter-Integrated Circuit. Conecta vários dispositivos com apenas dois fios: SDA (dados) e SCL (clock). Cada um tem um endereço único no barramento.

Muito popular em sensores ambientais — temperatura, umidade, pressão barométrica.

Diagrama: microcontrolador ligado por SDA + SCL a sensores de temperatura (`0x44`), umidade (`0x40`) e pressão (`0x76`) — mesmas 2 linhas para dezenas de sensores.

## Entradas analógicas

Nem toda grandeza é binária: a luminosidade varia de forma contínua. O ADC (conversor analógico-digital) transforma uma tensão contínua em um valor numérico.

Um LDR, por exemplo, normalmente é lido através de uma entrada analógica.

## Qual interface escolher?

| Interface | Velocidade  | Dispositivos          | Melhor uso                                     |
| --------- | ----------- | --------------------- | ---------------------------------------------- |
| GPIO      | —           | 1 por pino            | Sinal binário simples (botão, LED)             |
| UART      | Baixa/média | 1 (ponto a ponto)     | Módulo externo (GPS, Bluetooth)                |
| SPI       | Alta        | Poucos (1 CS cada)    | Alta amostragem (acelerômetro, tela)           |
| I2C       | Média       | Dezenas (endereçados) | Vários sensores no mesmo barramento            |
| Analógica | —           | 1 por pino ADC        | Sinal contínuo (luminosidade, umidade do solo) |

## Irrigação inteligente de uma horta comunitária

Um único projeto de IoT combinando três interfaces diferentes ao mesmo tempo:

- **Entrada analógica:** umidade do solo
- **I2C:** temperatura e umidade do ar
- **GPIO:** relé aciona a bomba d'água

Todas conectadas ao microcontrolador.
