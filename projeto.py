import openpyxl
import os

def capturar_protecao_original(caminho_original):
    """Lê o arquivo original e mapeia a proteção de cada aba."""
    try:
        wb_orig = openpyxl.load_workbook(caminho_original)
        protecoes = {}
        for sheet in wb_orig.worksheets:
            # Armazenamos o objeto de proteção completo (contém hash, salt, etc.)
            protecoes[sheet.title] = sheet.protection
        return protecoes
    except Exception as e:
        print(f"Erro ao ler arquivo original: {e}")
        return None

def processar_planilha(caminho_alvo, modo, caminho_origem=None):
    try:
        wb = openpyxl.load_workbook(caminho_alvo)
        
        if modo == '1': # DESBLOQUEAR
            for sheet in wb.worksheets:
                sheet.protection.disable() # Remove todas as travas
            sufixo = "_desbloqueado"
            print("Removendo proteções...")

        elif modo == '2': # BLOQUEAR (Clonar Hash)
            protecoes_originais = capturar_protecao_original(caminho_origem)
            if not protecoes_originais:
                return
            
            for sheet in wb.worksheets:
                if sheet.title in protecoes_originais:
                    # Copia o objeto de proteção do original para o novo
                    sheet.protection = protecoes_originais[sheet.title]
                    print(f"Aba '{sheet.title}' bloqueada com o hash original.")
                else:
                    print(f"Aviso: Aba '{sheet.title}' não encontrada no original. Pulando...")
            sufixo = "_bloqueado_hash"

        # Salva o resultado
        novo_caminho = caminho_alvo.replace(".xlsx", f"{sufixo}.xlsx")
        wb.save(novo_caminho)
        print(f"\nSucesso! Arquivo salvo em: {novo_caminho}")

    except Exception as e:
        print(f"Erro ao processar: {e}")

# --- Interface Simples ---
print("--- GERENCIADOR DE PROTEÇÃO EXCEL ---")
opcao = input("Deseja: [1] Desbloquear ou [2] Bloquear com Hash original? ")

if opcao == '1':
    arquivo = input("Caminho da planilha para DESBLOQUEAR: ").strip('"')
    if os.path.exists(arquivo):
        processar_planilha(arquivo, '1')
    else:
        print("Arquivo não encontrado.")

elif opcao == '2':
    arquivo_alvo = input("Caminho da planilha que você quer BLOQUEAR (a editada): ").strip('"')
    arquivo_origem = input("Caminho da planilha ORIGINAL (que tem a senha/hash): ").strip('"')
    
    if os.path.exists(arquivo_alvo) and os.path.exists(arquivo_origem):
        processar_planilha(arquivo_alvo, '2', arquivo_origem)
    else:
        print("Um dos arquivos não foi encontrado. Verifique os caminhos.")
else:
    print("Opção inválida.")