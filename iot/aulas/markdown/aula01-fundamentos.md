# IoT — Conceitos Fundamentais

## Agenda

- Introdução
- Indústria 4.0
- IoT
- MQTT
- Mosquitto

## Introdução

- Evolução do conceito de indústria
- Linha de montagem Modelo T
- Linha de montagem moderna

## Indústria 4.0

- A Indústria 4.0 é um conceito multidisciplinar muito amplo e pode ser definida como a Quarta Revolução Industrial, englobando um amplo sistema de tecnologias avançadas que estão mudando a produção e os modelos de negócios.
- A Indústria 4.0 está relacionada à integração do ser humano no processo de fabricação visando a melhoria contínua e evitando desperdícios.
- A figura exibe um trabalhador que está verificando a operação de robôs e visualizando dados (ex.: estatísticas de produção) no computador (ou qualquer outro dispositivo).
- Nesse tipo de cenário, dispositivos podem ser introduzidos para monitorar mais dados relacionados com a produção e condições de segurança dos trabalhadores, por exemplo.

## Indústria 4.0 e Internet das Coisas

E o que uma coisa tem com a outra?

- O termo Internet das Coisas (IoT) foi introduzido no Massachusetts Institute of Technology (MIT), no final dos anos 1990, com o significado de conectar coisas ou objetos à Internet.
- A IoT fornece integração de vários tipos de sensores e objetos que podem se comunicar diretamente entre si sem intervenção humana.
- A IoT tem sido aplicada em diversos setores, como por exemplo a agricultura, automação industrial e residencial e saúde.
- Tecnologias de IoT são amplamente utilizadas na Indústria 4.0.

### Aplicações

- **Indústria:** uso de dispositivos para medir a produtividade em tempo real, uso de sensores para verificar as condições do maquinário e antecipar problemas, aquisição de imagens para verificar a qualidade dos produtos.
- **Agricultura:** monitoramento de umidade do solo, temperatura e umidade do ar para ativar ou desativar sistemas de irrigação, aquisição de imagens para verificar problemas.
- **Saúde:** monitoramento de sinais vitais de pacientes.

### Segurança do trabalho

- **Sánchez et al. (2020):** desenvolvimento de um EPI inteligente que pode responder em tempo real aos riscos presentes nos locais de trabalho. Uma rede de sensores localizada em um capacete e um cinto monitoram o estado do trabalhador e o ambiente. Os dados coletados pelo sistema podem ser visualizados pelo usuário em um tablet ou smartphone. Por exemplo, se o trabalhador estiver em um ambiente pouco iluminado, uma lanterna no capacete é ativada automaticamente.
- **Aqueveque et al. (2017):** desenvolvimento de um dispositivo para monitoramento contínuo da frequência cardíaca e respiratória de mineiros em altitudes elevadas. Os dados são enviados para uma estação central.
- **Silva (2023):** desenvolvimento de sistema de verificação automática do uso de EPIs. O sistema pode ser integrado em diversos cenários (acionamento de alarmes, liberação de catracas, armazenamento de estatísticas para definir a necessidade de treinamentos etc.).

### Dispositivos para IoT

Os pequenos dispositivos que podem ser usados em fábricas e em várias aplicações de IoT podem trabalhar sob severas restrições de recursos, como por exemplo, bateria limitada, pouco poder de computação e pouca memória.

- Exemplos: Arduino e ESP32 combinados com sensores diversos.
- Exemplos de protocolos de redes sem fio usados em IoT: Bluetooth, Wi-Fi, LoRa.
- Exemplo: Modem 4G/5G.

### Possíveis arquiteturas

Arquitetura com gateway:

1. Dispositivos
2. Gateway
3. Serviço em nuvem
4. Usuário

Arquitetura com conexão direta:

1. Dispositivo com conexão
2. Nuvem
3. Usuário

E quanto ao protocolo de camada de aplicação?

## Protocolo MQTT

- O Message Queue Telemetry Transport (MQTT) foi inventado pela IBM no final dos anos 90. É um protocolo que provê comunicação assíncrona e que pode ser implementado em dispositivos com muitas restrições, como baixo poder computacional. O padrão para troca de mensagens é publicação/assinatura e o MQTT suporta criptografia.
- Quando um dispositivo na rede deseja receber certas informações, ele se inscreve fazendo uma solicitação para outro elemento da rede que pode gerenciar publicações e assinaturas.
- O MQTT define dois tipos de entidades: um intermediário (broker) e os clientes. O broker é um servidor que recebe todas as mensagens dos clientes e, em seguida, roteia essas mensagens para os clientes de destino. Os dispositivos que desejam divulgar informações também o fazem por meio do broker.
- A identificação de mensagens no MQTT é feita por meio de tópicos semelhantes ao conceito de URI (Uniform Resource Identifier — cadeia de caracteres compacta para identificar recursos da internet).
- Embora o broker represente um ponto de fragilidade na rede por centralizar a comunicação, ele permite o desacoplamento entre as partes comunicantes. Isso não é possível em modelos de comunicação cliente/servidor. Existem soluções que usam brokers redundantes ou brokers operando em clusters para mitigar essa fraqueza.

### Exemplo

- O sensor de temperatura publica o valor "25" no tópico "temp".
- O MQTT Broker, por sua vez, enviará esta mensagem para todos os dispositivos que se inscreverem neste tópico.
- Um único dispositivo pode publicar mensagens sobre vários tópicos e, ao mesmo tempo, assinar vários tópicos.

### Pacote MQTT

- O pacote MQTT tem três campos — cabeçalho fixo, cabeçalho variável e carga útil (payload), que também tem tamanho variável.
- O campo cabeçalho fixo está presente em todos os pacotes e o tamanho é de 2 bytes. Cabeçalho variável e carga útil não estão presentes em todos os pacotes.

## Mosquitto

- O Eclipse Mosquitto é um broker de software livre que implementa o protocolo MQTT. Ele foi escrito em linguagem C, é leve e adequado para uso em diversos dispositivos.
- O projeto Mosquitto também fornece uma biblioteca C para implementar clientes MQTT e os clientes MQTT de linha de comando `mosquitto_pub` e `mosquitto_sub`.
- O Mosquitto pode ser utilizado no Linux e no Windows.

### Instalação

- Linux Ubuntu (comandos exibidos como imagem nos slides).

### Como rodar o broker

- No Linux ele é inicializado automaticamente junto com o sistema.
- Para parar o serviço e iniciar novamente (comandos exibidos como imagem nos slides).

### Uso dos clientes `mosquitto_sub` e `mosquitto_pub`

- Assinatura de tópico
- Publicação
- Assinatura: dados recebidos

## Referências

- Material professora Ma. Janaína Lemos
- Material professor Dr. Lúcio R. Prade
- [mosquitto.org](https://mosquitto.org/)
- [mqtt.org](https://mqtt.org/)
