# Lista global para armazenar todos os pacientes (cada paciente será um dicionário)
pacientes = []

def exibir_menu():
    """Exibe o menu de opções do sistema."""
    print("\n=== SISTEMA CLÍNICA VIDA+ ===")
    print("1. Cadastrar paciente")
    print("2. Ver estatísticas")
    print("3. Buscar paciente")
    print("4. Listar todos os pacientes")
    print("5. Sair")

def cadastrar_paciente():
    """Permite cadastrar informações de pacientes (nome, idade, telefone)."""
    print("\n--- CADASTRO DE PACIENTE ---")
    
    nome = input("Nome do paciente: ")
    telefone = input("Telefone: ")
    
    # Tratamento de erro para a idade (Requisito: Trate possíveis erros de entrada)
    while True:
        try:
            idade_str = input("Idade: ")
            idade = int(idade_str)
            if idade <= 0 or idade > 120:
                print("Idade inválida. A idade deve ser um número positivo e realista.")
                continue
            break
        except ValueError:
            print("Entrada inválida. Por favor, digite a idade como um número inteiro.")
            
    # Criação do dicionário do paciente
    novo_paciente = {
        'nome': nome,
        'idade': idade,
        'telefone': telefone
    }
    
    # Adiciona o dicionário à lista de pacientes (Requisito: Use listas e dicionários)
    pacientes.append(novo_paciente)
    print("Paciente cadastrado com sucesso!")


def ver_estatisticas():
    """Calcula e exibe as estatísticas básicas da clínica."""
    if not pacientes:
        print("\nNão há pacientes cadastrados para calcular estatísticas.")
        return

    total_pacientes = len(pacientes)
    print(f"\n--- ESTATÍSTICAS DA CLÍNICA ---")
    print(f"Número total de pacientes cadastrados: {total_pacientes}")
    
    idades = [p['idade'] for p in pacientes]
    idade_media = sum(idades) / total_pacientes
    print(f"Idade média dos pacientes: {idade_media:.1f} anos")
    
    # Encontrar paciente mais novo/velho
    paciente_mais_novo = min(pacientes, key=lambda p: p['idade'])
    paciente_mais_velho = max(pacientes, key=lambda p: p['idade'])
    
    print(f"Paciente mais novo: {paciente_mais_novo['nome']} ({paciente_mais_novo['idade']} anos)")
    print(f"Paciente mais velho: {paciente_mais_velho['nome']} ({paciente_mais_velho['idade']} anos)")


def buscar_paciente():
    """Permite buscar um paciente pelo nome."""
    if not pacientes:
        print("\nNão há pacientes cadastrados para realizar a busca.")
        return
        
    print("\n--- BUSCAR PACIENTE ---")
    nome_busca = input("Digite o nome ou parte do nome do paciente: ").strip().lower()
    
    encontrados = []
    for paciente in pacientes:
        if nome_busca in paciente['nome'].lower():
            encontrados.append(paciente)
            
    if encontrados:
        print(f"\nForam encontrados {len(encontrados)} paciente(s):")
        for i, p in enumerate(encontrados, 1):
            print(f"--- Resultado {i} ---")
            print(f"Nome: {p['nome']}")
            print(f"Idade: {p['idade']}")
            print(f"Telefone: {p['telefone']}")
    else:
        print(f"Nenhum paciente encontrado com o termo '{nome_busca}'.")


def listar_pacientes():
    """Exibe todos os pacientes cadastrados de forma organizada."""
    if not pacientes:
        print("\nNão há pacientes cadastrados.")
        return
        
    print("\n--- LISTA DE PACIENTES CADASTRADOS ---")
    for i, paciente in enumerate(pacientes, 1):
        print(f"[{i}] Nome: {paciente['nome']} | Idade: {paciente['idade']} | Tel: {paciente['telefone']}")
    print("-" * 35)


def principal():
    """Função principal que executa o sistema em loop (Requisito: funcionar em loop)."""
    while True:
        exibir_menu()
        
        try:
            opcao = input("Escolha uma opção: ")
            
            if opcao == '1':
                cadastrar_paciente()
            elif opcao == '2':
                ver_estatisticas()
            elif opcao == '3':
                buscar_paciente()
            elif opcao == '4':
                listar_pacientes()
            elif opcao == '5':
                print("Encerrando o sistema. Até mais!")
                break
            else:
                print("Opção inválida. Por favor, escolha um número de 1 a 5.")
        except Exception as e:
            # Captura erros gerais, embora o tratamento específico esteja nas funções
            print(f"Ocorreu um erro inesperado na execução: {e}")
            
# Inicia o programa
if __name__ == "__main__":
    principal()