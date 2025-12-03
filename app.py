from flask import Flask, render_template_string
import time
import random

app = Flask(__name__)

HTML_INDEX = """
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>Sistema de Pedidos - MAD</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f3f3f3;
            margin: 0;
            padding: 0;
            text-align: center;
        }
        header {
            background: #0056b3;
            color: white;
            padding: 20px;
            font-size: 24px;
        }
        .container {
            margin-top: 40px;
        }
        a.button {
            display: inline-block;
            padding: 12px 20px;
            background: #007bff;
            color: white;
            border-radius: 6px;
            text-decoration: none;
            margin: 10px;
            transition: 0.2s;
        }
        a.button:hover {
            background: #0056b3;
        }
        footer {
            margin-top: 50px;
            padding: 10px;
            font-size: 13px;
            color: #555;
        }
    </style>
</head>
<body>

<header>
    Sistema de Pedidos - MAD
</header>

<div class="container">
    <h2>Painel de Testes</h2>
    <p>Escolha uma ação para testar o comportamento da aplicação.</p>

    <a class="button" href="/consultar">Consultar Pedido</a>
    <a class="button" href="/calcular_frete">Calcular Frete</a>
</div>

<footer>
    Aplicação simples para testes de performance - Apache JMeter
</footer>

</body>
</html>
"""


# ------------------------------
# Rotas reais do sistema
# ------------------------------

# Página inicial com interface
@app.route('/')
def home():
    return render_template_string(HTML_INDEX)

# Rota 2: Consultar Pedido
@app.route('/consultar')
def consultar():
    time.sleep(0.2)
    return "Status do Pedido: Em trânsito"

# Rota 3: Calcular Frete (pesado)
@app.route('/calcular_frete')
def frete():
    atraso = random.uniform(0.5, 1.0)
    time.sleep(atraso)
    return f"Frete calculado em {atraso:.2f} segundos"


# ------------------------------
# Executar servidor
# ------------------------------
if __name__ == '__main__':
    app.run(debug=False, port=5000)



"""
=========================================
 COMO RODAR ESSA APLICAÇÃO (rápido)
=========================================

1. Instale o Flask (se ainda não tiver):
   pip install flask

2. Salve este arquivo como: app.py

3. Execute o servidor:
   python app.py

4. Abra no navegador:
   http://localhost:5000/

Pronto! A interface estará funcionando para uso normal
e também para testes com Apache JMeter.
"""
