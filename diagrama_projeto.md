# Diagrama do Projeto - Agente de Leitura de Propostas PDF

## Arquitetura do Sistema

```
┌─────────────────────────────────────────────────────────────────┐
│                    AGENTE DE LEITURA PDF                        │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   INPUT PDFs    │    │   PROCESSAMENTO │    │     OUTPUT      │
│                 │    │                 │    │                 │
│ ┌─────────────┐ │    │ ┌─────────────┐ │    │ ┌─────────────┐ │
│ │ proposta1.pdf│ │───▶│ │ Extração de │ │───▶│ │ Relatórios  │ │
│ └─────────────┘ │    │ │   Texto     │ │    │ └─────────────┘ │
│ ┌─────────────┐ │    │ └─────────────┘ │    │ ┌─────────────┐ │
│ │ proposta2.pdf│ │    │ ┌─────────────┐ │    │ │ Dados JSON  │ │
│ └─────────────┘ │    │ │ Análise de  │ │    │ └─────────────┘ │
│ ┌─────────────┐ │    │ │ Padrões     │ │    │ ┌─────────────┐ │
│ │ proposta3.pdf│ │    │ └─────────────┘ │    │ │ Estatísticas│ │
│ └─────────────┘ │    │ ┌─────────────┐ │    │ └─────────────┘ │
└─────────────────┘    │ │ Estruturação│ │    └─────────────────┘
                       │ │ de Dados    │ │
                       │ └─────────────┘ │
                       └─────────────────┘
```

## Fluxo de Processamento

```
┌─────────────┐
│ Arquivo PDF │
└──────┬──────┘
       │
       ▼
┌─────────────────┐
│ PyPDF2.extract  │
│ Extração Texto  │
└──────┬──────────┘
       │
       ▼
┌─────────────────┐
│ Regex Patterns  │
│ Busca Padrões   │
└──────┬──────────┘
       │
       ▼
┌─────────────────┐
│ Estruturação    │
│ Cliente, Valor, │
│ Data, Produtos  │
└──────┬──────────┘
       │
       ▼
┌─────────────────┐
│ Armazenamento   │
│ Lista/JSON      │
└─────────────────┘
```

## Componentes Principais

### 1. AgentePDF (Classe Principal)
```
┌─────────────────────────────────────┐
│            AgentePDF                │
├─────────────────────────────────────┤
│ + propostas_processadas: list       │
├─────────────────────────────────────┤
│ + extrair_texto_pdf()              │
│ + analisar_proposta()              │
│ + processar_pdf()                  │
│ + gerar_relatorio()                │
│ + salvar_dados()                   │
└─────────────────────────────────────┘
```

### 2. Padrões de Extração
```
┌─────────────────────────────────────┐
│         Regex Patterns              │
├─────────────────────────────────────┤
│ Cliente: (?:cliente|empresa):\s*    │
│ Valor: R\$\s*[\d.,]+               │
│ Data: \d{1,2}[\/\-]\d{1,2}[\/\-]   │
│ Vendedor: (?:vendedor|consultor):   │
│ Produtos: (?:produto|serviço):      │
└─────────────────────────────────────┘
```

## Estrutura de Arquivos

```
alberto-project/
├── agente_pdf.py          # Código principal
├── requirements.txt       # Dependências
├── instalar.sh           # Script instalação
├── diagrama_projeto.md   # Este arquivo
└── dados/                # Pasta para PDFs
    ├── propostas_processadas.json
    └── *.pdf
```

## Interface do Usuário

```
┌─────────────────────────────────────┐
│     AGENTE DE LEITURA PDF           │
├─────────────────────────────────────┤
│ 1. Processar PDF individual         │
│ 2. Processar múltiplos PDFs         │
│ 3. Ver relatório                    │
│ 4. Salvar dados                     │
│ 5. Sair                             │
└─────────────────────────────────────┘
```

## Dados Extraídos

```
┌─────────────────────────────────────┐
│           Proposta                  │
├─────────────────────────────────────┤
│ • arquivo_origem                    │
│ • cliente                           │
│ • valor_total                       │
│ • data_proposta                     │
│ • vendedor                          │
│ • produtos[]                        │
│ • valores_encontrados[]             │
│ • texto_completo                    │
│ • data_processamento                │
└─────────────────────────────────────┘
```
