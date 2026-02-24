import subprocess
from concurrent.futures import ThreadPoolExecutor

print(r"""Bem-vindo ao scanner de IPs locais.
Oferecemos 2 tipos de scan:
	1) Scan Profundo: testa cada cada sub-rede e cada host. Pode demorar mais e talvez saturar a rede ou travar a máquina(opera em 1000 threads);
	2) Scan Normal(recomendado) irá scanear apenas a sub-rede que você escolher, mais rápido e seguro(opera em 50 threads.

Esse é um projeto que criei para aprendizado.

    \|/
   --O--
    /|\
     I
    [P]
   [-S-]   Scan_IP_local.py
  [--C--]
 [---A---]  By Inti B. L. da Luz
[----N----]
""")

local = "192.168"
total = 0

def ping(ip):
    result = subprocess.run(
        ["ping", "-c", "1", "-W", "1", ip],  
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    if result.returncode == 0:
        return ip
    return None

scantype = input("Você quer um scan profundo(SP) ou um scan normal(SN)? SP/SN: ").upper()
if scantype == "SP":
	print("Iniciando o scan, isso pode demorar e forçar a CPU...")
	ips = [f"{local}.{x}.{i}" for x in range(1, 255) for i in range(1,255)]
	with ThreadPoolExecutor(max_workers=1000) as executor:
	    	results = executor.map(ping, ips)
elif scantype == "SN":
	subrede = input("Você optou pelo scan normal, informe a subrede: ")

	if subrede.isdigit():
		print("Iniciando o scan...")
		ips = [f"{local}.{subrede}.{i}" for i in range(1,255)]
		with ThreadPoolExecutor(max_workers=50) as executor:
			results = executor.map(ping, ips)
	else:
		print("\nInforme apenas números >:(")
		exit()
else:
	print("\nResponda apenas com SP ou SN >:(")
	exit()

ativos = [ip for ip in results if ip]

for ip in ativos:
    print(f"{ip} está ativo")

print(f"Total de hosts ativos: {len(ativos)}")
