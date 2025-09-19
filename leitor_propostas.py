#!/usr/bin/env python3
import json
import os
from datetime import datetime

class LeitorPropostas:
    def __init__(self):
        self.propostas = []
    
    def carregar_proposta_json(self, arquivo):
        """Carrega proposta de arquivo JSON"""
        with open(arquivo, 'r', encoding='utf-8') as f:
            proposta = json.load(f)
            self.propostas.append(proposta)
            return proposta
    
    def carregar_proposta_txt(self, arquivo):
        """Carrega proposta de arquivo texto"""
        with open(arquivo, 'r', encoding='utf-8') as f:
            conteudo = f.read()
            proposta = {
                'arquivo': arquivo,
                'conteudo': conteudo,
                'data_leitura': datetime.now().isoformat()
            }
            self.propostas.append(proposta)
            return proposta
    
    def listar_propostas(self):
        """Lista todas as propostas carregadas"""
        if not self.propostas:
            print("Nenhuma proposta carregada.")
            return
        
        for i, proposta in enumerate(self.propostas, 1):
            print(f"\n--- Proposta {i} ---")
            if 'cliente' in proposta:
                print(f"Cliente: {proposta.get('cliente', 'N/A')}")
            if 'valor' in proposta:
                print(f"Valor: R$ {proposta.get('valor', 'N/A')}")
            if 'arquivo' in proposta:
                print(f"Arquivo: {proposta['arquivo']}")
            if 'conteudo' in proposta:
                print(f"Conteúdo: {proposta['conteudo'][:100]}...")
    
    def buscar_por_cliente(self, nome_cliente):
        """Busca propostas por nome do cliente"""
        encontradas = []
        for proposta in self.propostas:
            if 'cliente' in proposta and nome_cliente.lower() in proposta['cliente'].lower():
                encontradas.append(proposta)
        return encontradas

def main():
    leitor = LeitorPropostas()
    
    while True:
        print("\n=== LEITOR DE PROPOSTAS ===")
        print("1. Carregar proposta JSON")
        print("2. Carregar proposta TXT")
        print("3. Listar propostas")
        print("4. Buscar por cliente")
        print("5. Sair")
        
        opcao = input("\nEscolha uma opção: ")
        
        if opcao == '1':
            arquivo = input("Caminho do arquivo JSON: ")
            try:
                leitor.carregar_proposta_json(arquivo)
                print("Proposta carregada com sucesso!")
            except Exception as e:
                print(f"Erro ao carregar: {e}")
        
        elif opcao == '2':
            arquivo = input("Caminho do arquivo TXT: ")
            try:
                leitor.carregar_proposta_txt(arquivo)
                print("Proposta carregada com sucesso!")
            except Exception as e:
                print(f"Erro ao carregar: {e}")
        
        elif opcao == '3':
            leitor.listar_propostas()
        
        elif opcao == '4':
            cliente = input("Nome do cliente: ")
            encontradas = leitor.buscar_por_cliente(cliente)
            if encontradas:
                print(f"\nEncontradas {len(encontradas)} proposta(s):")
                for prop in encontradas:
                    print(f"- {prop.get('cliente', 'N/A')}: R$ {prop.get('valor', 'N/A')}")
            else:
                print("Nenhuma proposta encontrada.")
        
        elif opcao == '5':
            break
        
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    main()
