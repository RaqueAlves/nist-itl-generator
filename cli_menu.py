import os
from nist_core import GeradorNist

def exibir_menu():
    mapa_versoes = {
        '1': ('2000', '0300'),
        '2': ('2007', '0400'),
        '3': ('2011', '0502'),
    }
    
    input_dir = 'input_images'
    output_dir = 'output_files'

    os.makedirs(input_dir, exist_ok=True)
    os.makedirs(output_dir, exist_ok=True)

    while True:
        print("\n" + "="*45)
        print("🛠️  NIST GENERATOR - CLI MENU")
        print("="*45)
        print("1. Gerar NIST 2000\n" + "2. Gerar NIST 2007\n" + "3. Gerar NIST 2011\n" + "4. Gerar NIST 2008 (XML)\n" + "5. Gerar NIST 2011 (XML)\n" + "0. Sair")
        print("="*45)
        
        opcao = input("Escolha uma opção: ")

        if opcao == '0':
            print("\nEncerrando...\n")
            break

        if opcao not in mapa_versoes and opcao != '5' and opcao != '4':
            print("\n[-] Opção inválida.")
            continue

        arquivos_disponiveis = [f for f in os.listdir(input_dir) if f.lower().endswith(('.jpg', '.jpeg'))]
        
        if not arquivos_disponiveis:
            print(f"\n[-] ERRO: Nenhuma imagem encontrada na pasta '{input_dir}/'.")
            print("Adicione pelo menos um arquivo JPG lá dentro e tente novamente.")
            continue

        print("\nImagens disponíveis na pasta de input:")
        for i, arq in enumerate(arquivos_disponiveis):
            print(f"[{i}] {arq}")
        
        escolha_img = input(f"\nEscolha o número da imagem (Padrão: 0): ")
        
        try:
            idx = int(escolha_img) if escolha_img.strip() != "" else 0
            imagem_escolhida = arquivos_disponiveis[idx]
        except (ValueError, IndexError):
            print("\n[-] Seleção inválida. Usando a primeira imagem da lista por padrão.")
            imagem_escolhida = arquivos_disponiveis[0]

        caminho_imagem = os.path.join(input_dir, imagem_escolhida)
        nome_base = os.path.splitext(imagem_escolhida)[0]

        try:
            if opcao in mapa_versoes:
                versao_nome, codigo = mapa_versoes[opcao]
                caminho_saida = os.path.join(output_dir, f"{nome_base}_{versao_nome}.nist")
                
                caminho_final = GeradorNist.gerar_binario(caminho_imagem, caminho_saida, codigo)
                print(f"\n[+] SUCESSO: Arquivo salvo em:\n  -> {caminho_final}")
                
            elif opcao == '4':
                caminho_saida = os.path.join(output_dir, f"{nome_base}_2008_XML.xml")
                
                caminho_final = GeradorNist.gerar_xml_2008(caminho_imagem, caminho_saida)
                print(f"\n[+] SUCESSO: Arquivo salvo em:\n  -> {caminho_final}")
            
            elif opcao == '5':
                caminho_saida = os.path.join(output_dir, f"{nome_base}_2011_XML.xml")
                
                caminho_final = GeradorNist.gerar_xml(caminho_imagem, caminho_saida)
                print(f"\n[+] SUCESSO: Arquivo salvo em:\n  -> {caminho_final}")
                
        except Exception as e:
            print(f"\n[-] ERRO DURANTE A GERAÇÃO: {e}")

if __name__ == '__main__':
    os.system('cls' if os.name == 'nt' else 'clear')
    exibir_menu()