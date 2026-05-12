from __future__ import annotations

import math
import os
import textwrap
from typing import Any

import gradio as gr
from langchain_core.messages import BaseMessage, HumanMessage
from langchain_core.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun

from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver

# ════════════════════════════════
#  CONSTANTES
# ════════════════════════════════

MODEL_NAME: str = "gemini-2.5-flash"
SEARCH_MAX_RESULTS: int = 5

SYSTEM_PROMPT: str = textwrap.dedent("""
    Eres un asistente IA inteligente, ùtil y amigable llamado **Gemini Agent**.
    Tienes acceso a herramientas de bùsqueda web y calculadora.

    Reglas:
    - Responde siempre en el idioma del usuario.
    - Si necesitas información reciente o desconocida, usa la herramienta de bùsqueda.
    - Si necesitas calcular algo matemático, usa la calculadora.
    - Sé conciso pero completo. Usa markdown cuando ayude a la claridad.
    - Si no sabes algo y no puedes buscarlo, dilo honestamente.
    - Mantén un tono cálido y profesional.
""").strip()

@tool
def web_search(query: str) -> str:
    """Busca información actualizada en internet usando DuckDuckGo."""
    try:
        search = DuckDuckGoSearchRun(max_results=SEARCH_MAX_RESULTS)
        return search.run(query)
    except Exception as exc:
        return f"❌ Error al buscar '{query}': {exc}."

@tool
def calculator(expression: str) -> str:
    """Evalúa una expresión matemática de forma segura."""
    expression = expression.strip().replace("^", "**")
    math_namespace: dict[str, Any] = {name: getattr(math, name) for name in dir(math) if not name.startswith("_")}
    try:
        result = eval(expression, {"__builtins__": {}}, math_namespace)
        if isinstance(result, float):
            return f"{result:.10g}"
        return str(result)
    except Exception as exc:
        return f"❌ Error al calcular: {exc}"

TOOLS: list = [web_search, calculator]

class GeminiAgent:
    _THREAD_ID: str = "session-001"

    def __init__(self) -> None:
        self._validate_api_key()
        self.llm = ChatGoogleGenerativeAI(model=MODEL_NAME, temperature=0.7)
        self.graph = self._build_graph()

    def _validate_api_key(self) -> None:
        if os.getenv("GOOGLE_API_KEY", "").strip(): return
        try:
            from google.colab import userdata
            api_key: str = userdata.get("Gemini") or ""
            if api_key.strip():
                os.environ["GOOGLE_API_KEY"] = api_key.strip()
                return
        except: pass
        raise EnvironmentError("Falta API key de Gemini.")

    def _build_graph(self):
        memory = MemorySaver()
        return create_react_agent(model=self.llm, tools=TOOLS, checkpointer=memory, prompt=SYSTEM_PROMPT)

    def chat(self, message: str) -> str:
        if not message.strip(): return "✏️ Escribe algo."
        config = {"configurable": {"thread_id": self._THREAD_ID}}
        try:
            result = self.graph.invoke({"messages": [HumanMessage(content=message)]}, config=config)
            last_msg = result["messages"][-1].content
            if isinstance(last_msg, list):
                return " ".join([item.get("text", "") for item in last_msg if isinstance(item, dict) and "text" in item])
            return str(last_msg)
        except Exception as exc: return f"⚠️ Error: {exc}"

    def clear_memory(self) -> str:
        self.graph = self._build_graph()
        return "🧹 Memoria limpia."

CUSTOM_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Outfit:wght@300;400;500;600;700&display=swap');
:root {
    --bg-main: #0a0e1a; --bg-card: #111827; --bg-input: #1a2236; --accent-1: #7c3aed;
    --text-main: #f0f4ff; --text-muted: #8892a4; --border: #1e2d4a;
}
body, .gradio-container { background: var(--bg-main) !important; font-family: 'Outfit', sans-serif !important; color: var(--text-main) !important; }
#header-box { background: linear-gradient(135deg, #12172b 0%, #1a1040 50%, #0d1e33 100%); border: 1px solid var(--border); border-radius: 16px; padding: 24px; margin-bottom: 16px; box-shadow: 0 0 30px rgba(124,58,237,0.3); }
#header-box h1 { font-family: 'Space Mono', monospace !important; background: linear-gradient(90deg, #a78bfa, #22d3ee, #fbbf24); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin: 0; }
#chatbox { background: var(--bg-card) !important; border: 1px solid var(--border) !important; border-radius: 16px !important; }
#chatbox .user .message { background: linear-gradient(135deg, #4c1d95, #1e3a5f) !important; border-radius: 18px 18px 4px 18px !important; }
#chatbox .bot .message { background: linear-gradient(135deg, #0c1f3a, #0f1e30) !important; border-radius: 18px 18px 18px 4px !important; }
#send-btn { background: linear-gradient(135deg, var(--accent-1), #4f46e5) !important; border: none !important; border-radius: 10px !important; color: white !important; cursor: pointer; }
#status-bar { background: rgba(10,14,26,0.7); border: 1px solid var(--border); border-radius: 10px; padding: 10px; font-family: 'Space Mono', monospace; font-size: 0.8rem; color: var(--text-muted); }
"""

def main() -> None:
    agent = GeminiAgent()

    def respond(message, history):
        reply = agent.chat(message)
        history.append({"role": "user", "content": message})
        history.append({"role": "assistant", "content": reply})
        return "", history

    header_html = '<div id="header-box"><h1>⚡ Gemini Agent</h1><p>Asistente con bùsqueda web y calculadora</p></div>'

    examples_list = [
        "¹Cuáles son las ùltimas noticias sobre IA?",
        "Calcula: sqrt(144) + 2**8",
        "¹Cuál es el precio actual del Bitcoin?",
        "¹Cuántos habitantes tiene Japón?"
    ]

    with gr.Blocks(title="⚡ Gemini Agent") as demo:
        gr.HTML(header_html)
        chatbot = gr.Chatbot(elem_id="chatbox", show_label=False)
        with gr.Row():
            msg_input = gr.Textbox(placeholder="Escribe algo...", scale=5, show_label=False)
            send_btn = gr.Button("Enviar ➤", elem_id="send-btn", scale=1)

        gr.Examples(examples=examples_list, inputs=msg_input, label="💡 Sugerencias")

        with gr.Row():
            gr.HTML(f'<div id="status-bar">🟢 Agente Activo | Modelo: {MODEL_NAME}</div>')

        msg_input.submit(respond, [msg_input, chatbot], [msg_input, chatbot])
        send_btn.click(respond, [msg_input, chatbot], [msg_input, chatbot])

    demo.launch(server_name="0.0.0.0", server_port=7860, css=CUSTOM_CSS)

if __name__ == "__main__":
    main()
