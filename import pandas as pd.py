import pandas as pd
import json

# Carrega TODAS as abas da planilha
excel_file = "Prazo-de-entrega-Transportadoras-2.0.xlsx"
planilha = pd.read_excel(excel_file, sheet_name=None)

dados = {}
transportadoras = []

for nome_aba, df in planilha.items():
    transportadoras.append(nome_aba)
    for _, row in df.iterrows():
        cidade = str(row.get('CIDADE', '')).strip().upper()
        uf = str(row.get('UF', '')).strip().upper()
        prazo = int(row.get('PRAZO', 0))
        regio = str(row.get('REGIO', '')).strip()
        
        if cidade and cidade not in dados:
            dados[cidade] = {}
        if cidade and uf not in dados[cidade]:
            dados[cidade][uf] = {}
        if cidade:
            dados[cidade][uf][nome_aba] = {'prazo': prazo, 'regio': regio}

# Salva JSON otimizado
with open('dados_prazos_completos.json', 'w', encoding='utf-8') as f:
    json.dump(dados, f, ensure_ascii=False, indent=2)

print(f"✅ JSON gerado! {len(dados)} cidades, {len(transportadoras)} transportadoras")
print("Transportadoras:", ', '.join(transportadoras))
