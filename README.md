<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0a192f,100:64ffda&height=160&section=header&text=Scan%20IP%20Local%20%F0%9F%94%8D&fontColor=ccd6f6&fontSize=44&fontAlignY=38&desc=Scanner%20de%20hosts%20na%20rede%20local%20em%20Python&descAlignY=60&descSize=16" width="100%" alt="Banner Scan IP Local"/>

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black)
![macOS](https://img.shields.io/badge/macOS-000000?style=for-the-badge&logo=apple&logoColor=white)
![Sem dependências](https://img.shields.io/badge/depend%C3%AAncias-nenhuma-64ffda?style=for-the-badge)

</div>

## 📋 Descrição

Script em Python que **varre a rede local (`192.168.x.x`)** e mostra quais hosts respondem ao **ping**.
Foi feito para aprender na prática:

- 🧵 Programação concorrente com `ThreadPoolExecutor`
- ⚙️ Execução de comandos do sistema com `subprocess`
- 🌐 Endereçamento IPv4 e sub-redes
- 💻 Interface interativa no terminal

## 🚀 Funcionalidades

| Modo | Alcance | Threads | Quando usar |
|------|---------|---------|-------------|
| **SN — Scan Normal** ✅ *recomendado* | Uma sub-rede (`192.168.<sub-rede>.1–254`) | 50 | Uso do dia a dia: rápido e leve |
| **SP — Scan Profundo** | Todas as sub-redes e hosts (`192.168.1–254.1–254`) | 1000 | Varredura completa; demora e pode pesar na CPU e na rede |

## 📦 Pré-requisitos

- Python 3.x (só biblioteca padrão)
- Comando `ping` no estilo Linux/macOS (`-c` e `-W`)
- Permissão para testar a rede

> ⚠️ **Windows:** o `ping` do Windows usa `-n` e `-w` no lugar de `-c` e `-W`. Rode pelo **WSL** ou troque os parâmetros na função `ping()`.

## 💻 Como usar

```bash
git clone https://github.com/intibohmann/scan-ip-local.git
cd scan-ip-local
python3 scan_IP_local.py
```

Depois, siga as perguntas:

1. Escolha **SP** (profundo) ou **SN** (normal)
2. No Scan Normal, informe o número da sub-rede (ex.: `1` para `192.168.1.x`)

### Exemplo de saída

```text
Você quer um scan profundo(SP) ou um scan normal(SN)? SP/SN: SN
Você optou pelo scan normal, informe a subrede: 1
Iniciando o scan...
192.168.1.1 está ativo
192.168.1.10 está ativo
Total de hosts ativos: 2
```

## ⚙️ Como funciona

1. Monta a lista de IPs a partir do prefixo `192.168` (variável `local`)
2. Distribui os pings entre as threads do `ThreadPoolExecutor`
3. Cada ping envia **1 pacote** (`-c 1`) com **timeout de 1 s** (`-W 1`)
4. Os IPs que responderam são listados no final, com o total

## 🛠️ Personalização

| O quê | Onde |
|-------|------|
| Faixa de rede | variável `local` |
| Número de threads | parâmetro `max_workers` |
| Timeout do ping | parâmetro `-W` |

## ⚠️ Avisos importantes

- Use **somente** em redes que você tem permissão para testar
- O Scan Profundo pode ser visto como atividade suspeita por sistemas de segurança
- O desempenho depende da sua máquina e da rede

## 👨‍💻 Autor

Feito por **[Inti B. L. da Luz](https://github.com/intibohmann)** como projeto de aprendizado — veja mais no meu [portfólio](https://intibohmann.github.io/portifolio-inti/).

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:64ffda,100:0a192f&height=100&section=footer" width="100%" alt="Rodapé"/>
