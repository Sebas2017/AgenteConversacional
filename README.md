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

### Interfaz principal
![Interfaz principal del Gemini Agent](screenshots/main_ui.png)

### Ejemplo: búsqueda web en tiempo real
![Búsqueda web en tiempo real](screenshots/web_search.png)

### Ejemplo: calculadora matemática
![Calculadora matemática](screenshots/calculator.png)

> Para agregar capturas: crea una carpeta `screenshots/` en el repositorio y sube las imágenes con esos nombres, o actualiza las rutas según tus archivos.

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
