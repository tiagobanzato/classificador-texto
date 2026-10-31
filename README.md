# AI Text Classifier

Automatic text classification system built with **Python** and **Java**. A machine learning model trained with scikit-learn sorts customer messages into categories such as Technical Support, Cancellation, Delivery and Billing.

---

## How it works

```
User sends a text
        ↓
Java (Spring Boot), port 8080
        ↓ forwards to
Python (Flask), port 5000
        ↓ passes to
scikit-learn model (trained from scratch)
        ↓ returns the category
Python → Java → User
```

What makes this project different: **the model was trained from scratch**, with no dependency on external AI services such as ChatGPT or Gemini.

---

## Tech stack

| Language | Framework | Role |
|----------|-----------|------|
| Python | Flask + scikit-learn | Trains the model and exposes it as an API |
| Java | Spring Boot | Receives requests and calls the Python service |

---

## Running locally

### 1. Start the Python service (port 5000)

```bash
cd python
pip install flask scikit-learn
python app.py
```

### 2. Start the Java service (port 8080)

```bash
cd java
./mvnw spring-boot:run
```

### 3. Test it

```bash
curl -X POST http://localhost:8080/classificar \
  -H "Content-Type: application/json" \
  -d '"meu computador não liga"'
```

**Response:**
```json
{
  "categoria": "Suporte Técnico"
}
```

> The model is trained on Portuguese text, so the examples and category names are in Portuguese.

---

## Project structure

```
classificador-texto/
├── python/
│   └── app.py              # ML model + Flask API
└── java/
    └── src/
        ├── controller/     # Receives requests
        └── service/        # Calls the Python service
```

---

## Categories

| Category | Example input | Meaning |
|----------|---------------|---------|
| Suporte Técnico | "meu computador não liga" | Technical support: "my computer won't turn on" |
| Cancelamento | "quero cancelar meu plano" | Cancellation: "I want to cancel my plan" |
| Entrega | "cadê meu pedido?" | Delivery: "where is my order?" |
| Financeiro | "fui cobrado errado" | Billing: "I was charged incorrectly" |

---

## Author

**Tiago Banzato**  
Software developer · Dublin, Ireland

[![GitHub](https://img.shields.io/badge/GitHub-tiagobanzato-black?logo=github)](https://github.com/tiagobanzato)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-banzato-0A66C2?logo=linkedin)](https://www.linkedin.com/in/banzato)
