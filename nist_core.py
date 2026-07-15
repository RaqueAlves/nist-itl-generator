import os
import base64
import nistitl

class GeradorNist:
    """Motor central para geração de arquivos NIST. Ideal para automação de testes."""
    
    @staticmethod
    def gerar_binario(caminho_imagem, nome_saida, codigo_versao):
        """Gera um arquivo .nist binário (2000, 2007, 2008, 2011)."""
        if not os.path.exists(caminho_imagem):
            raise FileNotFoundError(f"Imagem base '{caminho_imagem}' não encontrada.")

        msg = nistitl.Message()
        msg.TOT = 'TEST_FACE'
        msg[0].TCN = 'TCN_001'
        msg[0].VER = codigo_versao

        r2 = nistitl.AsciiRecord(2)
        msg += r2
        r2.IDC = 1

        r10 = nistitl.AsciiRecord(10)
        msg += r10
        r10.IDC = 2
        r10.SRC = 'QA_ENV'

        with open(caminho_imagem, 'rb') as f:
            r10.DATA = f.read()

        with open(nome_saida, 'wb') as f:
            f.write(msg.NIST)

        return os.path.abspath(nome_saida)

    @staticmethod
    def gerar_xml(caminho_imagem, nome_saida):
        """Gera um arquivo XML (2011) com a imagem em Base64."""
        if not os.path.exists(caminho_imagem):
            raise FileNotFoundError(f"Imagem base '{caminho_imagem}' não encontrada.")

        with open(caminho_imagem, 'rb') as f:
            imagem_b64 = base64.b64encode(f.read()).decode('utf-8')

        xml_conteudo = f"""<?xml version="1.0" encoding="UTF-8"?>
<itl:NISTBiometricInformationExchangePackage xmlns:itl="http://biometrics.nist.gov/standard/2011">
    <itl:PackageInformationRecord>
        <itl:TransactionVersionText>0502</itl:TransactionVersionText>
    </itl:PackageInformationRecord>
    <itl:PackageFacialAndSMTImageRecord>
        <itl:FaceImage>
            <itl:ImageData>{imagem_b64}</itl:ImageData>
        </itl:FaceImage>
    </itl:PackageFacialAndSMTImageRecord>
</itl:NISTBiometricInformationExchangePackage>"""

        with open(nome_saida, 'w', encoding='utf-8') as f:
            f.write(xml_conteudo)

        return os.path.abspath(nome_saida)
    
    @staticmethod
    def gerar_xml_2008(caminho_imagem, nome_saida):
        """Gera um arquivo XML (2008) com a imagem em Base64."""
        if not os.path.exists(caminho_imagem):
            raise FileNotFoundError(f"Imagem base '{caminho_imagem}' não encontrada.")

        with open(caminho_imagem, 'rb') as f:
            imagem_b64 = base64.b64encode(f.read()).decode('utf-8')

        xml_conteudo = f"""<?xml version="1.0" encoding="UTF-8"?>
<itl:NISTBiometricInformationExchangePackage xmlns:itl="http://biometrics.nist.gov/standard/2008">
    <itl:PackageInformationRecord>
        <itl:TransactionVersionText>0500</itl:TransactionVersionText>
    </itl:PackageInformationRecord>
    <itl:PackageFacialAndSMTImageRecord>
        <itl:FaceImage>
            <itl:ImageData>{imagem_b64}</itl:ImageData>
        </itl:FaceImage>
    </itl:PackageFacialAndSMTImageRecord>
</itl:NISTBiometricInformationExchangePackage>"""

        with open(nome_saida, 'w', encoding='utf-8') as f:
            f.write(xml_conteudo)

        return os.path.abspath(nome_saida)