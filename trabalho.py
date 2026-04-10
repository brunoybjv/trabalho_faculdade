# Listas globais para armazenamento de dados
pecas_aprovadas = []
pecas_reprovadas = []
caixas_fechadas = []
caixa_atual = []

def validar_qualidade(peso, cor, comprimento):
    """Analisa se a peça atende aos requisitos técnicos da indústria."""
    # Critérios definidos no desafio
    peso_ok = 95 <= peso <= 105
    cor_ok = cor.lower() in ['azul', 'verde']
    comprimento_ok = 10 <= comprimento <= 20
    
    if not peso_ok:
        return False, f"Peso fora do padrão ({peso}g)"
    if not cor_ok:
        return False, f"Cor '{cor}' não permitida"
    if not comprimento_ok:
        return False, f"Comprimento fora do padrão ({comprimento}cm)"
    
    return True, "Aprovada"

def gerenciar_caixas(peca):
    """Controla o armazenamento em caixas de 10 unidades."""
    global caixa_atual
    caixa_atual.append(peca)
    
    if len(caixa_atual) == 10:
        caixas_fechadas.append(list(caixa_atual))
        caixa_atual.clear()
        print("\n[SISTEMA] Caixa atingiu 10 peças e foi fechada com sucesso!")

def cadastrar_peca():
    """Opção 1: Entrada de dados e processamento."""
    print("\n--- CADASTRO DE NOVA PEÇA ---")
    id_peca = input("ID da Peça: ")
    peso = float(input("Peso (g): "))
    cor = input("Cor (azul/verde): ")
    comprimento = float(input("Comprimento (cm): "))
    
    aprovada, status = validar_qualidade(peso, cor, comprimento)
    peca = {"id": id_peca, "peso": peso, "cor": cor, "comprimento": comprimento, "status": status}
    
    if aprovada:
        pecas_aprovadas.append(peca)
        gerenciar_caixas(peca)
        print("✅ Resultado: PEÇA APROVADA.")
    else:
        pecas_reprovadas.append(peca)
        print(f"❌ Resultado: PEÇA REPROVADA. Motivo: {status}")

def listar_pecas():
    """Opção 2: Exibição detalhada do inventário."""
    print("\n--- PEÇAS APROVADAS ---")
    for p in pecas_aprovadas:
        print(f"ID: {p['id']} | Cor: {p['cor']} | Status: {p['status']}")
    
    print("\n--- PEÇAS REPROVADAS ---")
    for p in pecas_reprovadas:
        print(f"ID: {p['id']} | Motivo: {p['status']}")

def remover_peca():
    """Opção 3: Remoção de registro por ID."""
    id_busca = input("\nDigite o ID da peça que deseja remover: ")
    # Busca nas duas listas
    for lista in [pecas_aprovadas, pecas_reprovadas]:
        for p in lista:
            if p['id'] == id_busca:
                lista.remove(p)
                print(f"🗑️ Peça {id_busca} removida com sucesso.")
                return
    print("⚠️ ID não encontrado.")

def mostrar_caixas():
    """Opção 4: Status do armazenamento."""
    print(f"\n📦 Caixas Fechadas: {len(caixas_fechadas)}")
    print(f"📦 Peças na Caixa Atual: {len(caixa_atual)}/10")

def gerar_relatorio_final():
    """Opção 5: Consolidação de dados para gestão."""
    print("\n===============================")
    print("      RELATÓRIO CONSOLIDADO     ")
    print("===============================")
    print(f"Total Aprovadas: {len(pecas_aprovadas)}")
    print(f"Total Reprovadas: {len(pecas_reprovadas)}")
    print(f"Total de Caixas Utilizadas: {len(caixas_fechadas) + (1 if caixa_atual else 0)}")
    print("===============================\n")

def menu_principal():
    """Estrutura de controle do sistema."""
    while True:
        print("\n--- SISTEMA DE GESTÃO INDUSTRIAL ---")
        print("1. Cadastrar Peça")
        print("2. Listar Peças")
        print("3. Remover Peça")
        print("4. Listar Caixas")
        print("5. Gerar Relatório e Sair")
        
        opcao = input("Selecione: ")
        
        if opcao == '1': cadastrar_peca()
        elif opcao == '2': listar_pecas()
        elif opcao == '3': remover_peca()
        elif opcao == '4': mostrar_caixas()
        elif opcao == '5': 
            gerar_relatorio_final()
            break
        else: print("Opção inválida.")

if __name__ == "__main__":
    menu_principal()