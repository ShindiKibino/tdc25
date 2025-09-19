# Diagrama de Sequência - Processamento de Proposta

```
Usuário    AgentePDF    PyPDF2    RegexEngine    JSONOutput
   │           │           │           │            │
   │ processar_pdf() │      │           │            │
   ├──────────────▶│       │           │            │
   │           │   │       │           │            │
   │           │ extrair_texto_pdf()   │            │
   │           ├──────────▶│           │            │
   │           │           │ extract_text()         │
   │           │           ├─────────▶ │            │
   │           │           │ ◀─────────┤            │
   │           │ ◀─────────┤           │            │
   │           │           │           │            │
   │           │ analisar_proposta()   │            │
   │           ├──────────────────────▶│            │
   │           │           │ buscar_cliente()       │
   │           │           │ ◀─────────┤            │
   │           │           │ buscar_valores()       │
   │           │           │ ◀─────────┤            │
   │           │           │ buscar_data()          │
   │           │           │ ◀─────────┤            │
   │           │ ◀─────────────────────┤            │
   │           │           │           │            │
   │           │ salvar_dados()        │            │
   │           ├─────────────────────────────────▶ │
   │           │           │           │ write_json()
   │           │           │           │ ◀──────────┤
   │           │ ◀────────────────────────────────┤ │
   │ ◀─────────┤           │           │            │
   │           │           │           │            │
```

## Estados do Sistema

```
┌─────────────┐    processar_pdf()    ┌─────────────┐
│   INICIAL   ├─────────────────────▶ │ PROCESSANDO │
└─────────────┘                      └──────┬──────┘
       ▲                                     │
       │                                     │ sucesso
       │ reset()                             ▼
┌─────────────┐    gerar_relatorio()  ┌─────────────┐
│  COMPLETO   │ ◀─────────────────────┤  ANALISADO  │
└─────────────┘                      └─────────────┘
       │                                     │
       │ salvar_dados()                      │ erro
       ▼                                     ▼
┌─────────────┐                      ┌─────────────┐
│   SALVO     │                      │    ERRO     │
└─────────────┘                      └─────────────┘
```
