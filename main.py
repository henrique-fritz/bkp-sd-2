import socket
import time
import random

# --------------------------
# CONFIGURAÇÕES
# --------------------------

HOST_SERVIDOR = '127.0.0.1' 
PORT_SERVIDOR = 65432

def main():
    """Tenta conectar um único cliente ao servidor."""
    # Usando 'with' para garantir que o socket seja fechado automaticamente
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            print("Tentando entrar na barbearia...")
            s.connect((HOST_SERVIDOR, PORT_SERVIDOR))
            
            # Espera a resposta do servidor (até 1024 bytes)
            resposta = s.recv(1024)
            
            if resposta == b'ESPERE':
                print(":white_check_mark: Consegui um lugar! Agora é só aguardar.")
            elif resposta == b'CHEIO':
                print(":x: A barbearia está cheia. Terei que voltar outra hora.")
            else:
                print(f"Recebi uma resposta inesperada do servidor: {resposta}")

    except ConnectionRefusedError:
        print(":no_entry: Não consegui me conectar ao servidor. A barbearia está fechada?")
    except Exception as e:
        print(f"Ocorreu um erro: {e}")


# --- BLOCO PRINCIPAL MODIFICADO ---
if __name__ == "__main__":
    print("Iniciando gerador de clientes...")
    while True:
        # Chama a função para simular a chegada de um cliente
        main()
        
        # Define um intervalo aleatório entre 2 e 6 segundos (você pode mudar esses valores)
        intervalo_de_chegada = random.uniform(2, 6)
        
        print(f"\n--- Próximo cliente chegará em {intervalo_de_chegada:.2f} segundos ---\n")
        
        # Espera o tempo definido antes de criar o próximo cliente
        time.sleep(intervalo_de_chegada)