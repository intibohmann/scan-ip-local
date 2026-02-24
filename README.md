# Scan IP Local 🔍

Um scanner de IPs locais desenvolvido em Python para aprendizado e prática de conceitos de rede e programação concorrente.
## 📋 Descrição

Este script realiza varredura de endereços IP na rede local, identificando quais hosts estão ativos através de ping. O projeto foi desenvolvido com foco em aprendizado, explorando conceitos como programação concorrente com ThreadPoolExecutor, subprocessos para execução de comandos do sistema, varredura de rede IPv4 e interface de linha de comando.
## 🚀 Funcionalidades

O script oferece dois tipos de scan:

### Scan Profundo (SP)

    Testa todas as sub-redes (1 a 254) e todos os hosts (1 a 254)

    Utiliza 1000 threads simultâneas

    Pode demandar muitos recursos da CPU e saturar a rede

    Processo mais demorado

### Scan Normal (SN) - RECOMENDADO

    Escaneia apenas uma sub-rede específica

    Utiliza 50 threads simultâneas

    Mais rápido e seguro

    Ideal para uso diário

## 📦 Pré-requisitos

    Python 3.x instalado

    Sistema operacional com suporte ao comando ping (Linux, macOS ou Windows)

    Permissões de rede adequadas

## 💻 Como usar

    copie o arquio do git scan_ip_local.py

    Abra o terminal ou prompt de comando

    Navegue até a pasta onde está o arquivo

    Execute o comando: python scan_ip_local.py

    Siga as instruções interativas:

        Escolha entre Scan Profundo (SP) ou Scan Normal (SN)

        Se optar pelo Scan Normal, informe o número da sub-rede

## Exemplo de uso:

Você quer um scan profundo(SP) ou um scan normal(SN)? SP/SN: SN
Você optou pelo scan normal, informe a subrede: 1
Iniciando o scan...
192.168.1.1 está ativo
192.168.1.10 está ativo
Total de hosts ativos: 2
## ⚙️ Como funciona

O script utiliza ThreadPoolExecutor para execução concorrente dos pings. O comando ping é executado com parâmetros otimizados: apenas 1 pacote (-c 1) e timeout de 1 segundo (-W 1). A varredura é feita na faixa de IPs 192.168.x.x, que é o padrão da maioria das redes locais.
## ⚠️ Avisos importantes

    Use apenas em redes que você tem permissão para testar

    O Scan Profundo pode ser detectado como atividade incomum por sistemas de segurança

    O desempenho depende da capacidade da sua máquina e rede

## 🛠️ Personalização

Você pode modificar alguns parâmetros no código:

    A faixa de rede padrão (variável local)

    O número de threads (parâmetro max_workers)

    O timeout do ping (parâmetro -W)

## 📚 Aprendizados

Este projeto aborda programação concorrente em Python, manipulação de subprocessos, conceitos de rede e IP, e interface de usuário em terminal.
✨ Créditos

Desenvolvido por Inti B. L. da Luz como projeto de aprendizado.
