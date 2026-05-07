# 🔍 Classificador de Texto com IA

Sistema de classificação automática de textos desenvolvido com **Python** e **Java**, onde um modelo de Machine Learning treinado com scikit-learn classifica mensagens em categorias como Suporte Técnico, Cancelamento, Entrega e Financeiro.

---

## 🧠 Como funciona

```
Usuário envia texto
        ↓
Java (Spring Boot) — porta 8080
        ↓ repassa para
Python (Flask) — porta 5000
        ↓ passa para
Modelo scikit-learn (treinado por você)
        ↓ retorna categoria
Python → Java → Usuário
```

A grande diferença desse projeto: **a IA foi treinada do zero**, sem depender de nenhum serviço externo como ChatGPT ou Gemini.

---

## 🚀 Tecnologias

| Linguagem | Framework | Função |
|-----------|-----------|--------|
| Python | Flask + scikit-learn | Treina o modelo e expõe como API |
| Java | Spring Boot | Recebe requisições e chama o Python |

---

## ▶️ Como rodar

### 1. Iniciar o Python (porta 5000)

```bash
cd python
pip install flask scikit-learn
python app.py
```

### 2. Iniciar o Java (porta 8080)

```bash
cd java
./mvnw spring-boot:run
```

### 3. Testar

```bash
curl -X POST http://localhost:8080/classificar \
  -H "Content-Type: application/json" \
  -d '"meu computador não liga"'
```

**Resposta:**
```json
{
  "categoria": "Suporte Técnico"
}
```

---

## 📂 Estrutura do projeto

```
classificador-texto/
├── python/
│   └── app.py          # Modelo ML + API Flask
└── java/
    └── src/
        ├── controller/ # Recebe requisições
        └── service/    # Chama o Python
```

---

## 📊 Categorias disponíveis

| Categoria | Exemplo de texto |
|-----------|-----------------|
| Suporte Técnico | "meu computador não liga" |
| Cancelamento | "quero cancelar meu plano" |
| Entrega | "cadê meu pedido?" |
| Financeiro | "fui cobrado errado" |

---

## 👨‍💻 Autor

**Tiago Banzato** — Estudante de ADS 3º período

[![GitHub](https://img.shields.io/badge/GitHub-tiagobanzato-black?logo=github)](https://github.com/tiagobanzato)
