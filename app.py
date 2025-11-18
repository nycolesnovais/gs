import pandas as pd
from flask import Flask, render_template

# ... (outras configurações do Flask)

@app.route('/')
def index():
    try:
        # Nome e caminho do seu arquivo CSV
        csv_file_path = 'data\Relação de empregados do regime CLT por cargo - 1º semestre 2025.csv' 
        
        # --- Configurações de Leitura ---
        df = pd.read_csv(
            csv_file_path, 
            sep=';',  # Altere para ',' ou outro, conforme o seu arquivo 
            encoding='utf-8' # Altere se necessário (ex: 'latin-1') 
        )
        # -----------------------------
        
        # Opcional: Filtre ou selecione apenas as colunas relevantes para o tema da GS [cite: 95]
        # Exemplo: df = df[['Ano', 'Setor', 'Taxa de Desemprego']]

        # Converte o DataFrame para HTML para ser exibido no template
        # Altere o 'classes' se o template exigir uma classe CSS específica
        tabela_html = df.to_html(classes='table table-striped', index=False)
        
        return render_template('index.html', table=tabela_html)
    
    except Exception as e:
        # Trate erros caso o arquivo não seja encontrado ou a leitura falhe
        return f"Erro ao carregar o CSV: {e}"

# ... (outras funções)