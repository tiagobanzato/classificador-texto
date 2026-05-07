from flask import Flask, request, jsonify
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
import pickle

app = Flask(__name__)

# Exemplos de treino - texto + categoria correta
textos = [
    "meu computador não liga", "a tela está quebrada", "internet não funciona",
    "esqueci minha senha", "não consigo fazer login", "sistema travando",
    "quero cancelar minha assinatura", "quero cancelar meu plano", "não quero mais o serviço",
    "como faço para cancelar", "quero encerrar minha conta",
    "cadê meu pedido", "meu produto não chegou", "prazo de entrega atrasou",
    "quero rastrear minha encomenda", "entrega errada",
    "quero um reembolso", "quero meu dinheiro de volta", "cobrança indevida",
    "fui cobrado errado", "quero estornar o pagamento"
]

categorias = [
    "Suporte Técnico", "Suporte Técnico", "Suporte Técnico",
    "Suporte Técnico", "Suporte Técnico", "Suporte Técnico",
    "Cancelamento", "Cancelamento", "Cancelamento",
    "Cancelamento", "Cancelamento",
    "Entrega", "Entrega", "Entrega",
    "Entrega", "Entrega",
    "Financeiro", "Financeiro", "Financeiro",
    "Financeiro", "Financeiro"
]

# Treinar o modelo
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(textos)
modelo = MultinomialNB()
modelo.fit(X, categorias)

@app.route('/classificar', methods=['POST'])
def classificar():
    texto = request.json.get('texto', '')
    X_novo = vectorizer.transform([texto])
    categoria = modelo.predict(X_novo)[0]
    return jsonify({'categoria': categoria})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)