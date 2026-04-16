import { useState, useRef, useEffect } from "react";
import ChatMessage from "./components/ChatMessage.jsx";
import ChatInput from "./components/ChatInput.jsx";

const WELCOME = {
  role: "assistant",
  response:
    "¡Hola! Soy **Sócrates**, tu asistente de estudio. Estoy aquí para guiarte a través del libro *Fundamentos de Informática* de Gregorio Fernández y Fernando Sáez Vacas.\n\nNo te daré las respuestas directamente — te ayudaré a **pensar y descubrirlas por ti mismo**.\n\n¿Qué tema de informática te gustaría explorar?",
  references: [],
  follow_up_question: null,
};

export default function App() {
  const [messages, setMessages] = useState([WELCOME]);
  const [loading, setLoading] = useState(false);
  const bottomRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, loading]);

  async function handleSend(text) {
    const userMsg = { role: "user", text };
    setMessages((prev) => [...prev, userMsg]);
    setLoading(true);

    try {
      const res = await fetch("/api/ask", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text }),
      });

      if (!res.ok) {
        throw new Error(`Error ${res.status}`);
      }

      const data = await res.json();
      setMessages((prev) => [...prev, { role: "assistant", ...data }]);
    } catch (err) {
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          response: `Ocurrió un error: ${err.message}. Verifica que la API key de Gemini esté configurada.`,
          references: [],
          follow_up_question: null,
        },
      ]);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="app">
      <header className="header">
        <div className="header-inner">
          <div className="logo">
            <span className="logo-icon">Σ</span>
            <div>
              <h1>Sócrates</h1>
              <p className="subtitle">Asistente Socrático de Estudio</p>
            </div>
          </div>
          <span className="badge">Fundamentos de Informática</span>
        </div>
      </header>

      <main className="chat-area">
        <div className="messages">
          {messages.map((msg, i) => (
            <ChatMessage key={i} message={msg} />
          ))}

          {loading && (
            <div className="message assistant">
              <div className="avatar">Σ</div>
              <div className="bubble">
                <div className="typing">
                  <span></span><span></span><span></span>
                </div>
              </div>
            </div>
          )}

          <div ref={bottomRef} />
        </div>
      </main>

      <ChatInput onSend={handleSend} disabled={loading} />
    </div>
  );
}
