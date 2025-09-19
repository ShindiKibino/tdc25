#!/usr/bin/env python3
import PyPDF2
import re
from datetime import datetime
import json

class AgentePDF:
    def __init__(self):
        self.propostas_processadas = []
    
    def extrair_texto_pdf(self, caminho_pdf):
        """Extrai texto completo do PDF"""
        texto = ""
        try:
            with open(caminho_pdf, 'rb') as arquivo:
                leitor = PyPDF2.PdfReader(arquivo)
                for pagina in leitor.pages:
                    texto += pagina.extract_text() + "\n"
        except Exception as e:
            print(f"Erro ao ler PDF: {e}")
            return None
        return texto
    
    def analisar_proposta(self, texto):
        """Analisa o texto e extrai informações da proposta"""
        proposta = {
            'data_processamento': datetime.now().isoformat(),
            'texto_completo': texto
        }
        
        # Buscar cliente
        cliente_match = re.search(r'(?:cliente|empresa|razão social):\s*([^\n]+)', texto, re.IGNORECASE)
        if cliente_match:
            proposta['cliente'] = cliente_match.group(1).strip()
        
        # Buscar valores monetários
        valores = re.findall(r'R\$\s*[\d.,]+', texto)
        if valores:
            # Pegar o maior valor como valor principal
            valores_numericos = []
            for valor in valores:
                num = re.sub(r'[R$\s]', '', valor).replace(',', '.')
                try:
                    valores_numericos.append(float(num))
                except:
                    continue
            if valores_numericos:
                proposta['valor_total'] = max(valores_numericos)
                proposta['valores_encontrados'] = valores
        
        # Buscar data da proposta
        data_match = re.search(r'(\d{1,2}[\/\-]\d{1,2}[\/\-]\d{4})', texto)
        if data_match:
            proposta['data_proposta'] = data_match.group(1)
        
        # Buscar vendedor
        vendedor_match = re.search(r'(?:vendedor|consultor|responsável):\s*([^\n]+)', texto, re.IGNORECASE)
        if vendedor_match:
            proposta['vendedor'] = vendedor_match.group(1).strip()
        
        # Buscar produtos/serviços
        produtos = re.findall(r'(?:produto|serviço|item):\s*([^\n]+)', texto, re.IGNORECASE)
        if produtos:
            proposta['produtos'] = produtos
        
        return proposta
    
    def processar_pdf(self, caminho_pdf):
        """Processa um PDF completo"""
        print(f"Processando: {caminho_pdf}")
        
        texto = self.extrair_texto_pdf(caminho_pdf)
        if not texto:
            return None
        
        proposta = self.analisar_proposta(texto)
        proposta['arquivo_origem'] = caminho_pdf
        
        self.propostas_processadas.append(proposta)
        return proposta
    
    def gerar_relatorio(self):
        """Gera relatório das propostas processadas"""
        if not self.propostas_processadas:
            print("Nenhuma proposta processada ainda.")
            return
        
        print("\n=== RELATÓRIO DE PROPOSTAS ===")
        total_valor = 0
        
        for i, proposta in enumerate(self.propostas_processadas, 1):
            print(f"\n--- Proposta {i} ---")
            print(f"Arquivo: {proposta.get('arquivo_origem', 'N/A')}")
            print(f"Cliente: {proposta.get('cliente', 'Não identificado')}")
            print(f"Valor Total: R$ {proposta.get('valor_total', 'N/A')}")
            print(f"Data: {proposta.get('data_proposta', 'N/A')}")
            print(f"Vendedor: {proposta.get('vendedor', 'N/A')}")
            
            if 'produtos' in proposta:
                print(f"Produtos: {', '.join(proposta['produtos'][:3])}")
            
            if proposta.get('valor_total'):
                total_valor += proposta['valor_total']
        
        print(f"\n--- RESUMO ---")
        print(f"Total de propostas: {len(self.propostas_processadas)}")
        print(f"Valor total: R$ {total_valor:,.2f}")
    
    def salvar_dados(self, arquivo_saida="propostas_processadas.json"):
        """Salva dados processados em JSON"""
        with open(arquivo_saida, 'w', encoding='utf-8') as f:
            json.dump(self.propostas_processadas, f, indent=2, ensure_ascii=False)
        print(f"Dados salvos em: {arquivo_saida}")

def main():
    agente = AgentePDF()
    
    while True:
        print("\n=== AGENTE DE LEITURA PDF ===")
        print("1. Processar PDF individual")
        print("2. Processar múltiplos PDFs")
        print("3. Ver relatório")
        print("4. Salvar dados")
        print("5. Sair")
        
        opcao = input("\nEscolha uma opção: ")
        
        if opcao == '1':
            caminho = input("Caminho do arquivo PDF: ")
            proposta = agente.processar_pdf(caminho)
            if proposta:
                print("\n--- DADOS EXTRAÍDOS ---")
                print(f"Cliente: {proposta.get('cliente', 'N/A')}")
                print(f"Valor: R$ {proposta.get('valor_total', 'N/A')}")
                print(f"Data: {proposta.get('data_proposta', 'N/A')}")
        
        elif opcao == '2':
            pasta = input("Caminho da pasta com PDFs: ")
            import os
            if os.path.exists(pasta):
                for arquivo in os.listdir(pasta):
                    if arquivo.lower().endswith('.pdf'):
                        caminho_completo = os.path.join(pasta, arquivo)
                        agente.processar_pdf(caminho_completo)
                print("Processamento concluído!")
            else:
                print("Pasta não encontrada!")
        
        elif opcao == '3':
            agente.gerar_relatorio()
        
        elif opcao == '4':
            agente.salvar_dados()
        
        elif opcao == '5':
            break
        
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    main()
