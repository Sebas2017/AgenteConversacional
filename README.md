---
title: AgenteConversacional
app_file: app.py
sdk: gradio
sdk_version: 6.14.0
---

# ⚡ Gemini Agent — Agente Conversacional con IA

Proyecto de fin de módulo de Programación. Un agente conversacional inteligente construido con **Google Gemini**, capaz de buscar información en internet en tiempo real y realizar cálculos matemáticos, todo desde una interfaz web moderna.

---

## ¿Qué hace y por qué?

La mayoría de los chatbots solo responden con conocimiento estático (lo que aprendieron durante el entrenamiento). Este agente va más allá: usa un patrón **ReAct** (Reasoning + Acting) para decidir cuándo necesita buscar información actualizada o resolver una operación matemática antes de responder.

**Capacidades principales:**

- Conversación natural en cualquier idioma
- Búsqueda web en tiempo real con DuckDuckGo
- Calculadora matemática segura (soporta funciones como `sqrt`, `sin`, `log`, etc.)
- Memoria de conversación dentro de la sesión

---

## Tecnologías utilizadas

| Capa | Tecnología |
|------|-----------|
| Modelo de lenguaje | Google Gemini 2.5 Flash (`gemini-2.5-flash`) |
| API del modelo | Google Generative AI (`langchain-google-genai`) |
| Orquestación del agente | LangGraph (`langgraph`) + LangChain (`langchain`) |
| Búsqueda web | DuckDuckGo Search (`duckduckgo-search`) |
| Interfaz de usuario | Gradio 6.x |
| Despliegue | HuggingFace Spaces |
| Lenguaje | Python 3.11+ |

---

## Instalación y ejecución local

### Prerrequisitos

- Python 3.11 o superior
- Una API Key de Google Gemini ([obtenerla aquí](https://aistudio.google.com/app/apikey))

### Pasos

```bash
# 1. Clonar el repositorio
git clone https://github.com/Sebas2017/AgenteConversacional
cd AgenteConversacional

# 2. Instalar dependencias
pip install -r requirements.txt
pip install "gradio>=6.14.0"

# 3. Configurar la API Key
export GOOGLE_API_KEY="tu_api_key_aqui"   # Linux/Mac
set GOOGLE_API_KEY=tu_api_key_aqui        # Windows CMD

# 4. Ejecutar la app
python app.py
```

La app estará disponible en `http://localhost:7860`

### Ejecución con Docker

```bash
# Construir la imagen
docker build -t gemini-agent .

# Ejecutar el contenedor
docker run -it -p 7860:7860 \
  -e GOOGLE_API_KEY="tu_api_key_aqui" \
  gemini-agent
```

---

## App desplegada

La aplicación está disponible en HuggingFace Spaces:

**[https://huggingface.co/spaces/Sebas2017HF/GeminiChat](https://huggingface.co/spaces/Sebas2017HF/GeminiChat)**

---

## Capturas de pantalla
### Ejemplo de la función de chat con Gemini
<img width="1095" height="743" alt="image" src="https://github.com/user-attachments/assets/2f5e7383-5ed9-47da-a2e2-d6d31cda3039" />

### Ejemplo de la calculadora funcionando
<img width="1471" height="899" alt="image" src="https://github.com/user-attachments/assets/8c739f50-e527-4574-939b-7ab567cef206" />

### Captura de Codigo de la calculadora
<img width="884" height="258" alt="image" src="https://github.com/user-attachments/assets/1a6c5173-2548-4f28-87b0-b015d0d03ec7" />

### Ejemplo: búsqueda web en tiempo real
<img width="1915" height="998" alt="image" src="https://github.com/user-attachments/assets/465b9397-ca82-4fe5-8cd4-dcd460043675" />

---

## Estructura del proyecto

```
.
├── app.py              # Lógica del agente y UI de Gradio
├── requirements.txt    # Dependencias Python
├── Dockerfile          # Imagen Docker para pruebas locales
└── README.md           # Este archivo
```

---

## Autor

Ejercicio de fin de módulo — Programación con IA
Modelo: `gemini-2.5-flash` | Framework: LangGraph + Gradio
