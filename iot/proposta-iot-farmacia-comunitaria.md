# Proposta de Solução IoT — Monitoramento da Cadeia de Frio em Farmácia Comunitária

Disciplina: Sistemas Computacionais Embarcados e IoT

## 1. Problema e Contexto

A UBS Santa Luzia, localizada no bairro Jardim Esperança — periferia de cidade de médio porte na região metropolitana do Paraná — atende aproximadamente 4.200 pessoas cadastradas, todas dependentes exclusivamente do Sistema Único de Saúde. A unidade dispõe de um refrigerador farmacêutico de imunobiológicos (Consul CRC28, 280 L) e de uma geladeira destinada à insulina de pacientes diabéticos. Ambos os equipamentos exigem manutenção rigorosa da faixa de +2 °C a +8 °C, conforme determinam a RDC ANVISA 430/2020 e o Manual de Rede de Frio do Programa Nacional de Imunizações (PNI/Ministério da Saúde).

O controle atual é inteiramente manual: a equipe afere a temperatura duas vezes ao dia com termômetro de máxima/mínima e registra os valores em planilha de papel. Esse procedimento deixa intervalos de até doze horas sem monitoramento, período suficiente para que uma falha passe despercebida. As principais causas de ruptura da cadeia de frio identificadas na unidade são: quedas de energia (ocorrência de aproximadamente duas vezes ao mês, com duração de uma a quatro horas), abertura inadvertida da porta do refrigerador, degelo manual mal executado que provoca congelamento parcial abaixo de +2 °C, e falha mecânica silenciosa do compressor.

Imunobiológicos como as vacinas contra hepatite B, tríplice viral, poliomielite e COVID-19 perdem eficácia de forma irreversível quando expostos a temperaturas fora da faixa recomendada por período superior a uma hora acumulada em vinte e quatro horas, conforme protocolo do PNI. O custo de reposição de um lote mensal para uma UBS de porte médio pode situar-se, a título ilustrativo, entre R$ 8.000 e R$ 25.000. Além do prejuízo financeiro ao erário público, a perda de um lote implica suspensão imediata da campanha de vacinação local, risco de surto de doenças imunopreveníveis e deslocamento forçado da população a outras unidades de saúde. Rupturas de cadeia de frio figuram entre as principais causas de perda de imunobiológicos no Brasil, evidenciando que o problema é sistêmico em todo o país.

A UBS Santa Luzia já possui roteador Wi-Fi 2,4 GHz com conexão de fibra óptica de 50 Mbps, o que representa infraestrutura suficiente para suportar uma solução de monitoramento contínuo. Não há, porém, qualquer sistema automatizado. A proposta aqui apresentada visa preencher essa lacuna por meio de uma solução IoT de baixo custo, com alarme local imediato e capacidade de operação autônoma durante quedas de energia ou de conectividade.

## 2. Sensores, Atuadores e Protocolo de Comunicação

### 2.1 Hardware: componentes e interfaces

O nó de sensoriamento é construído sobre o microcontrolador ESP32 (DevKit v1), que integra conectividade Wi-Fi 802.11 b/g/n e processamento suficiente para executar localmente a lógica de alarme. O custo de mercado nacional do ESP32 é de aproximadamente R$ 25 a R$ 35, viabilizando a replicação da solução em múltiplas unidades de saúde sem impacto orçamentário relevante.

| Componente | Grandeza medida | Interface | Papel no sistema |
| --- | --- | --- | --- |
| ESP32 DevKit v1 | — | — | Microcontrolador central: lê sensores, executa lógica de alarme, publica via MQTT |
| SHT31-D (Sensirion) | Temperatura do ar (±0,3 °C) e umidade relativa (±2% UR) | I2C (SDA/SCL, endereço 0x44/0x45) | Monitora temperatura ambiente e umidade externa do refrigerador |
| DS18B20 (Dallas/Maxim) — sonda à prova d'água | Temperatura interna do refrigerador (±0,5 °C) | 1-Wire (GPIO único + resistor pull-up 4,7 kΩ) | Medição direta do ar dentro do compartimento refrigerado |
| Buzzer piezoelétrico ativo | — | GPIO (saída digital) | Alarme sonoro local imediato, independente de rede |
| LED vermelho 5 mm | — | GPIO (saída digital, resistor 330 Ω) | Sinalização visual local de alarme |
| Módulo relé 5 V (1 canal) | — | GPIO (saída digital) | Aciona sirene externa ou lâmpada de sinalização no corredor (opcional) |
| Fonte 5 V/2 A + power bank | — | — | Alimentação principal e backup durante queda de energia |

A escolha das interfaces segue os princípios apresentados na disciplina. O barramento **I2C** (dois fios: SDA e SCL) foi adotado para o SHT31 porque permite endereçamento de múltiplos dispositivos no mesmo par de cabos — uma segunda unidade refrigeradora pode ser monitorada adicionando um segundo SHT31 no endereço 0x45, sem modificação de cabeamento. O protocolo **1-Wire** foi escolhido para o DS18B20 por ser uma interface serial de fio único, ideal para a sonda que penetra fisicamente no refrigerador por abertura vedada com silicone; cada sonda possui ROM ID de 64 bits gravado em fábrica, permitindo múltiplas sondas no mesmo pino GPIO. Os atuadores (buzzer, LED e relé) operam diretamente via **GPIO** em saída digital binária (HIGH/LOW): o buzzer ativo contém oscilador interno e responde em menos de um milissegundo ao nível lógico, garantindo alarme local em menos de um segundo após detecção de desvio térmico, sem dependência de protocolo de comunicação. Sensores analógicos como termistores NTC foram descartados por exigirem conversão ADC com calibração individual e oferecerem menor precisão.

```mermaid
flowchart LR
    SHT31["SHT31-D<br/>Sensor Temp. + Umidade<br/>ambiente externo"]
    DS18B20["DS18B20<br/>Sonda Temp. interna<br/>a prova dagua"]
    FONTE["Fonte 5V / 2A<br/>Power Bank backup"]

    ESP32["ESP32 DevKit v1<br/>Microcontrolador"]

    BUZZER["Buzzer Piezoelétrico<br/>Alarme Sonoro Local"]
    LED["LED Vermelho 5 mm<br/>Alarme Visual Local"]
    RELE["Módulo Relé 5V<br/>Sinalização Externa 127V"]

    SHT31 -->|"I2C — SDA pino 21 / SCL pino 22 — end. 0x44"| ESP32
    DS18B20 -->|"1-Wire — GPIO pino 4 — pull-up 4,7k"| ESP32
    FONTE -->|"5V — alimentação"| ESP32
    ESP32 -->|"GPIO — saída digital"| BUZZER
    ESP32 -->|"GPIO — 330 ohm — saída digital"| LED
    ESP32 -->|"GPIO — saída digital"| RELE
```

*Figura 1 — Ligação do hardware.*

### 2.2 Protocolo de comunicação: MQTT sobre Wi-Fi com Eclipse Mosquitto e TLS

O protocolo de aplicação escolhido é o **MQTT** (OASIS MQTT v3.1.1/v5.0), transportado sobre Wi-Fi e protegido por TLS 1.2/1.3 na porta 8883. O modelo **publish/subscribe** é naturalmente adequado à telemetria contínua: o ESP32 publica leituras em tópicos estruturados como URIs (por exemplo, `posto/geladeira01/temperatura_interna`), e múltiplos consumidores — painel local, broker na nuvem, serviço de notificação — assinam independentemente, sem acoplamento direto ao dispositivo. O overhead do protocolo é mínimo (cabeçalho fixo de apenas 2 bytes), adequado ao ESP32 como dispositivo restrito. O broker escolhido é o **Eclipse Mosquitto**, implementação open-source em linguagem C, leve o suficiente para rodar em Raspberry Pi com consumo marginal de CPU, disponível nativamente em pacotes apt. A qualidade de serviço **QoS 1** (at least once) é aplicada nos tópicos de alarme, garantindo entrega ao broker mesmo em condições de instabilidade momentânea de rede.

A tabela a seguir compara MQTT com as alternativas discutidas na disciplina:

| Protocolo | Ponto forte | Razão para não adotar neste cenário |
| --- | --- | --- |
| **LoRaWAN** | Distâncias superiores a 1 km, bateria de anos, zonas rurais sem Wi-Fi | Alcance excessivo e desnecessário; taxa de dados muito baixa (~250 bps típico); a UBS já possui Wi-Fi; gateway LoRa seria custo adicional injustificado |
| **Zigbee** | Redes de malha com dezenas de nós, domótica, automação predial | Exige coordenador dedicado; malha de roteamento superdimensionada para um ou dois nós; sem infraestrutura disponível |
| **CoAP** | Dispositivos extremamente restritos sem pilha TCP, modelo request/response REST | Sem modelo pub/sub nativo, ineficiente para telemetria contínua; ausência de broker que bufferize mensagens durante quedas de conectividade |
| **Bluetooth/BLE** | Wearables, curto alcance, pareamento direto com smartphone | Alcance insuficiente para atingir gateway em outra sala; sem roteamento de rede; não escala para múltiplos pontos de monitoramento |

## 3. Arquitetura Proposta (Edge, Fog e Cloud)

A solução adota arquitetura em três camadas — edge, fog e cloud — distribuindo responsabilidades de acordo com a latência exigida e a disponibilidade de conectividade em cada nível.

### Camada edge — ESP32 (junto ao refrigerador)

O ESP32 constitui o nó de borda. Realiza leituras do DS18B20 via 1-Wire e do SHT31 via I2C a cada trinta segundos. Localmente, compara o valor da sonda interna com o limiar de +2 °C a +8 °C: se a temperatura permanecer fora dessa faixa por sessenta segundos contínuos, o microcontrolador aciona imediatamente o buzzer e o LED via GPIO, com tempo de resposta inferior a um segundo. Essa decisão crítica — "a temperatura está fora da faixa segura agora?" — é tomada inteiramente na borda, sem latência de rede, e permanece funcional mesmo sem Wi-Fi ou internet. Um buffer circular em RAM armazena as últimas 120 leituras (equivalente a uma hora de dados) para reenvio ao broker fog assim que a conectividade for restabelecida, por meio de sessão MQTT persistente com QoS 1. O watchdog de hardware do ESP32 (TWDT) reinicia automaticamente o dispositivo em caso de travamento de software.

### Camada fog — Raspberry Pi 4 (sala de TI ou recepção da UBS)

O Raspberry Pi executa o broker Eclipse Mosquitto como serviço systemd com reinício automático. Atua como ponto focal de toda a comunicação interna: recebe publicações do ESP32 e, quando a internet está disponível, repassa as mensagens ao broker na nuvem via modo bridge do Mosquitto. Durante quedas de conectividade à internet, o broker fog armazena as mensagens com QoS 1 em disco e realiza replay cronológico assim que a conexão for restabelecida, garantindo continuidade do histórico sem perda de registros. Paralelamente, um servidor Node-RED ou Grafana rodando no próprio Raspberry Pi disponibiliza painel de monitoramento na rede local (LAN), acessível por qualquer computador da UBS via navegador, sem dependência de internet. Timestamps são sincronizados via NTP para integridade temporal dos dados. Backup diário em arquivo SQLite local complementa a resiliência da camada fog.

### Camada cloud — broker e banco de dados remotos

Na nuvem — implementável em AWS IoT Core, HiveMQ Cloud ou VPS própria da prefeitura — concentram-se o armazenamento histórico de longo prazo (banco de séries temporais InfluxDB ou PostgreSQL com TimescaleDB), o painel remoto via Grafana Cloud e uma API REST/JSON para consulta de séries históricas (`GET /api/v1/posto/geladeira01/temperatura?from=...&to=...`), que pode ser disponibilizada à Vigilância Sanitária para fins de auditoria regulatória. Quando uma mensagem de alarme chega ao tópico `posto/+/alarme`, um serviço de notificação dispara SMS e notificação push ao farmacêutico responsável técnico, com valor de temperatura e timestamp. A segurança é garantida por TLS 1.3 com autenticação mútua por certificado X.509: cada ESP32 possui certificado único gravado em flash; a conexão fog-cloud exige certificado de cliente emitido pela CA controlada pelo administrador do sistema. O acesso ao painel Grafana é protegido por usuário, senha e HTTPS; a API REST usa token Bearer (JWT) com escopo de leitura.

```mermaid
flowchart LR
    subgraph EDGE["EDGE — junto à geladeira"]
        DS18["DS18B20<br/>1-Wire<br/>Temp. interna"]
        SHT31["SHT31<br/>I2C<br/>Temp. + Umidade"]
        ESP32["ESP32<br/>Microcontrolador"]
        ALARM["Buzzer + LED<br/>Alarme local<br/>Funciona offline"]
        DS18 --> ESP32
        SHT31 --> ESP32
        ESP32 -->|"temp. fora de +2°C a +8°C"| ALARM
    end

    subgraph FOG["FOG — Raspberry Pi na UBS"]
        MOSQ["Eclipse Mosquitto<br/>Broker MQTT"]
        PANEL["Painel LAN<br/>Node-RED / Grafana"]
        BUF["Buffer local<br/>SQLite — resiliência"]
        MOSQ --> PANEL
        MOSQ --> BUF
    end

    subgraph CLOUD["CLOUD — Servidor Remoto"]
        CBROKER["Broker MQTT<br/>AWS IoT / HiveMQ"]
        DB["InfluxDB<br/>Histórico de séries"]
        APIREST["API REST/JSON<br/>Relatórios ANVISA"]
        NOTIF["Notificação<br/>SMS / Push App"]
        RESP["Farmacêutico<br/>Responsável Técnico"]
        CBROKER --> DB
        DB --> APIREST
        CBROKER --> NOTIF
        NOTIF --> RESP
    end

    ESP32 -->|"MQTT TLS — porta 8883"| MOSQ
    BUF -->|"Bridge MQTT — internet disponível"| CBROKER
```

*Figura 2 — Arquitetura em três camadas edge/fog/cloud.*

### 3.1 Pipeline de dados e comportamento offline

O fluxo de dados percorre o seguinte caminho: as leituras produzidas pelos sensores DS18B20 e SHT31 são ingeridas pelo ESP32, que as publica via Wi-Fi no broker Mosquitto rodando no Raspberry Pi (fog). A partir do fog, as mensagens são encaminhadas ao broker na nuvem (bridge MQTT). Na nuvem, o dado é persistido no banco de séries temporais e disponibilizado no painel remoto e na API REST. Em paralelo, o fog serve o painel local na LAN.

```mermaid
flowchart TB
    DS18["DS18B20 — 1-Wire<br/>Temp. interna — 30 s"]
    SHT31["SHT31 — I2C<br/>Temp. + Umidade — 30 s"]
    ESP32["ESP32<br/>Edge: lógica de alarme local<br/>Buffer RAM — 120 leituras"]

    DS18 --> ESP32
    SHT31 --> ESP32

    TOPICS["Tópicos MQTT publicados<br/>posto/geladeira01/temperatura_interna — QoS 0<br/>posto/geladeira01/temperatura_ambiente — QoS 0<br/>posto/geladeira01/alarme — QoS 1 retained<br/>posto/geladeira01/status — retained"]

    ESP32 -->|"MQTT TLS — porta 8883"| TOPICS

    MOSQ["Eclipse Mosquitto<br/>Broker MQTT — FOG<br/>Raspberry Pi"]

    TOPICS --> MOSQ

    PANEL["Painel LAN — Node-RED / Grafana<br/>disponível sem internet"]
    BUF["Buffer local — SQLite<br/>resiliência offline<br/>replay cronológico ao reconectar"]

    MOSQ --> PANEL
    MOSQ --> BUF

    CBROKER["Broker MQTT — Cloud<br/>TLS 1.3 + certificado cliente"]

    BUF -->|"Bridge MQTT — internet disponível"| CBROKER

    DB["InfluxDB / TimescaleDB<br/>Histórico de longo prazo"]
    NOTIF["Serviço de Notificação<br/>Twilio SMS / Push App"]

    CBROKER --> DB
    CBROKER --> NOTIF

    APIREST["API REST/JSON<br/>GET /api/v1/temperatura<br/>Conformidade ANVISA"]
    FARM["Farmacêutico Responsável Técnico<br/>notificado por SMS / Push"]

    DB --> APIREST
    NOTIF --> FARM
```

*Figura 3 — Pipeline de dados.*

O comportamento do sistema durante falhas de infraestrutura está resumido abaixo:

| Evento | Comportamento do sistema |
| --- | --- |
| Queda do Wi-Fi da UBS | Lógica de alarme local (buzzer/LED) continua operando. ESP32 tenta reconectar a cada 30 s. Buffer de leituras retido em RAM para reenvio posterior. |
| Fog sem acesso à internet | Mosquitto continua recebendo do ESP32. Painel LAN permanece disponível. Mensagens enfileiradas em disco para replay quando internet retornar. |
| Queda de energia | Power bank mantém ESP32 e Raspberry Pi por 2 a 4 horas. Buzzer soa imediatamente e de forma autônoma. Ao retornar energia, replay automático do buffer para a cloud. |

## 4. Impactos Sociais, Éticos, Ambientais e de Direitos Humanos

### 4.1 Social

A solução atende diretamente uma população periférica sem acesso a serviços privados de saúde, totalmente dependente do SUS. A preservação da cadeia de frio dos imunobiológicos reduz o risco de perda de lotes — cujo valor pode atingir R$ 25.000 — e evita a suspensão de campanhas de vacinação que impacta desproporcionalmente populações em situação de vulnerabilidade. O alarme local por buzzer e LED opera sem internet, o que é especialmente relevante em regiões com infraestrutura digital instável, onde quedas de conectividade são recorrentes.

O registro histórico contínuo viabiliza a conformidade com a RDC ANVISA 430/2020 e com as diretrizes do PNI/MS, evitando penalidades administrativas que poderiam ameaçar o funcionamento da própria unidade. A operação do painel local é simples e intuitiva, sem exigir conhecimentos técnicos avançados da equipe, o que favorece a adoção real e sustentada da ferramenta.

### 4.2 Ético

O sistema monitora dados de equipamento público — temperatura e umidade do refrigerador — e não dados de pacientes. Ainda assim, recomenda-se não armazenar logs de acesso à geladeira com granularidade que permita correlação com prontuários individuais de pacientes diabéticos, em conformidade com a Lei Geral de Proteção de Dados (LGPD, Lei 13.709/2018). As notificações SMS ao responsável técnico contêm exclusivamente dados de temperatura e timestamp.

O sistema não substitui a responsabilidade profissional do farmacêutico responsável técnico: é uma ferramenta de apoio à decisão, não um mecanismo de vigilância do comportamento dos trabalhadores. Os limiares de alarme devem ser ajustáveis, documentados e auditáveis, para evitar tanto falsos positivos — que gerariam descarte desnecessário de lotes válidos — quanto falsos negativos por configuração inadequada. Por fim, a adoção seletiva da solução apenas em unidades mais bem servidas aprofundaria desigualdades; recomenda-se política de implantação prioritária em UBS periféricas.

### 4.3 Ambiental

O consumo do ESP32 em transmissão Wi-Fi ativa é de aproximadamente 240 mW, e em modo normal de operação, de cerca de 80 mW — valores negligenciáveis frente ao consumo do refrigerador farmacêutico (~150 W). O hardware é de baixo custo e longa vida útil: ESP32 (~R$ 30) e Raspberry Pi 4 (~R$ 400) operam por mais de cinco anos com manutenção básica, reduzindo a geração de resíduo eletrônico relativa ao benefício obtido.

O impacto ambiental mais significativo é indireto: a prevenção do descarte de lotes de vacinas evita o desperdício de insumos farmacêuticos cujo processo de fabricação é energeticamente intenso e cuja cadeia de descarte é complexa, envolvendo resíduos biológicos de Classe B. Cada lote preservado representa, portanto, uma economia real de recursos naturais e energéticos ao longo de toda a cadeia produtiva.

### 4.4 Direitos Humanos

O acesso a vacinas é direito fundamental reconhecido pela Organização Mundial da Saúde e consagrado no artigo 196 da Constituição Federal brasileira, que estabelece a saúde como direito de todos e dever do Estado. Rupturas de cadeia de frio em UBS periféricas afetam desproporcionalmente populações em situação de vulnerabilidade socioeconômica: são as que têm menos mobilidade para buscar vacinação em outras unidades e as que mais dependem da proteção coletiva conferida por altas taxas de cobertura vacinal.

A solução proposta é tecnologia de equidade: custo total de hardware estimado entre R$ 500 e R$ 700 por ponto de monitoramento, com custo de infraestrutura de nuvem inferior a R$ 50 por mês — viável no orçamento municipal de saúde. A interface local (painel LAN acessível por computador da própria UBS) não exige que a equipe possua smartphone ou plano de dados pessoal, promovendo inclusão digital real. O alarme sonoro e visual é perceptível por diferentes perfis de trabalhadores; a notificação por SMS não pressupõe acesso a internet no dispositivo do responsável técnico — garantias de acessibilidade que tornam a solução funcional mesmo nas condições mais precárias de infraestrutura.

## Aviso de Caráter Fictício

A UBS Santa Luzia, o bairro Jardim Esperança, os equipamentos citados e todos os dados quantitativos apresentados (número de pessoas cadastradas, frequência de quedas de energia, custos de lotes, consumo elétrico e valores de implantação) são **fictícios e ilustrativos**, criados exclusivamente para fins acadêmicos no contexto deste Desafio extensionista. Não representam uma organização real nem medições de campo. As normas, protocolos técnicos e padrões citados na seção de Referências são reais e públicos, mas sua aplicação a este cenário é hipotética. Qualquer implantação real exige levantamento de requisitos junto à unidade de saúde, validação metrológica dos sensores e aprovação dos responsáveis técnicos e sanitários competentes.

## Referências

- ANVISA. **Resolução de Diretoria Colegiada — RDC nº 430, de 8 de outubro de 2020**: dispõe sobre as Boas Práticas de Distribuição, Armazenagem e de Transporte de Medicamentos. Brasília: Agência Nacional de Vigilância Sanitária, 2020.
- BRASIL. Ministério da Saúde. Secretaria de Vigilância em Saúde. **Manual de Rede de Frio do Programa Nacional de Imunizações (PNI)**. 5. ed. Brasília: Ministério da Saúde, 2017.
- BRASIL. **Constituição da República Federativa do Brasil de 1988**, art. 196. Brasília: Senado Federal, 1988.
- BRASIL. **Lei nº 13.709, de 14 de agosto de 2018** — Lei Geral de Proteção de Dados Pessoais (LGPD). Brasília, 2018.
- ORGANIZAÇÃO MUNDIAL DA SAÚDE (OMS/WHO). **Immunization in Practice: a practical guide for health staff** — módulo sobre cadeia de frio e manuseio de vacinas. Genebra: WHO, 2015.
- OASIS. **MQTT Version 3.1.1** e **MQTT Version 5.0** — OASIS Standard. Organization for the Advancement of Structured Information Standards, 2014/2019.
- ECLIPSE FOUNDATION. **Eclipse Mosquitto — An open source MQTT broker**. Documentação oficial do projeto.
- SENSIRION AG. **Datasheet SHT3x-DIS (SHT31) — Humidity and Temperature Sensor**. Stäfa, Suíça.
- MAXIM INTEGRATED / ANALOG DEVICES. **DS18B20 — Programmable Resolution 1-Wire Digital Thermometer, Datasheet**.
- ESPRESSIF SYSTEMS. **ESP32 Series Datasheet** e **ESP32 Technical Reference Manual**.
- PRADE, Lúcio René; LEMOS, Janaína. **Material didático da disciplina de Internet das Coisas** — Aulas 1 a 7 (Fundamentos; Sensores, Atuadores e Interfaces; Protocolos MQTT/CoAP/Bluetooth/Zigbee/LoRaWAN; Interoperabilidade e Nuvem; Arquiteturas Edge/Fog/Cloud; Wearables; IoT Aplicada a Problemas da Comunidade).
