# NIST Test Data Generator

Utilitário modular para geração de arquivos conteinerizados no padrão ANSI/NIST-ITL. Projetado para criar massas de dados para testes de QA em motores biométricos e mecanismos de certificação facial.

## Funcionalidades
Gera arquivos biométricos contendo o Record Type-10 a partir de imagens JPG base nas seguintes versões:
- NIST 2000, 2007, 2008 e 2011 (Binário)
- NIST 2011 XML (Padrão NIEM com imagem encapsulada em Base64)

## Estrutura do Projeto
- `nist_core.py`: Motor central de geração de arquivos (para uso em automação).
- `cli_menu.py`: CLI (Command Line Interface) para geração manual de arquivos.
- `input_images/`: Diretório de entrada. Coloque suas imagens de massa de teste `.jpg` aqui.
- `output_files/`: Diretório de saída. Onde os artefatos gerados serão salvos.

## Pré-requisitos e Instalação
1. Clone este repositório.
2. Certifique-se de ter o Python 3.x instalado.
3. Instale a biblioteca necessária executando:
   ```bash
   pip install -r requirements.txt
   ```

---

## 🚀 Como Usar: Modo Manual (Menu)
Ideal para gerar arquivos pontuais para testes exploratórios.
1. Coloque uma imagem chamada `mock_face.jpg` na raiz do projeto (ou dentro de `input_images`).
2. Abra o terminal e execute a interface:
   ```cmd
   python cli_menu.py
   ```
3. Escolha a versão desejada no menu e o arquivo será gerado.

---

## ⚙️ Como Usar: Automação e Massas de Teste (Para Desenvolvedores)
Para gerar massas de teste em lote ou integrar a um framework de automação, importe a classe estática `GeradorNist` do arquivo `nist_core.py`.

Abaixo está um exemplo de como um script de automação pode iterar sobre a pasta `input_images/` para gerar vários arquivos NIST 2011:

```python
import os
from nist_core import GeradorNist

input_folder = './input_images'
output_folder = './output_files'

# Lista todas as imagens JPG na pasta de entrada
images = [f for f in os.listdir(input_folder) if f.lower().endswith('.jpg')]

print(f"Iniciando geração de massa de teste ({len(images)} arquivos)...")

for image in images:
    image_path = os.path.join(input_folder, image)
    base_name = os.path.splitext(image)[0]
    output_path = os.path.join(output_folder, f"{base_name}_2011.nist")
    
    # Chama o motor para gerar o arquivo NIST 2011 (código '0502')
    final_path = GeradorNist.gerar_binario(image_path, output_path, '0502')
    
    print(f"Gerado: {final_path}")

print("Massa de teste gerada com sucesso!")
```
