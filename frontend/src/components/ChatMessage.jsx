import ReactMarkdown from "react-markdown";

export default function ChatMessage({ message }) {
  if (message.role === "user") {
    return (
      <div className="message user">
        <div className="bubble">{message.text}</div>
        <div className="avatar user-avatar">Tú</div>
      </div>
    );
  }

  const { response, references = [], follow_up_question } = message;

  return (
    <div className="message assistant">
      <div className="avatar">Σ</div>
      <div className="bubble">
        <ReactMarkdown>{response}</ReactMarkdown>

        {references.length > 0 && (
          <div className="references">
            <div className="ref-header">
              <span className="ref-icon">📖</span> Fuentes del libro
            </div>
            {references.map((ref, i) => (
              <div key={i} className="ref-card">
                <div className="ref-page">Página {ref.page}</div>
                <p className="ref-paragraph">"{ref.paragraph}"</p>
                <p className="ref-relevance">{ref.relevance}</p>
              </div>
            ))}
          </div>
        )}

        {follow_up_question && (
          <div className="follow-up">
            <span className="follow-up-icon">🤔</span>
            <p>{follow_up_question}</p>
          </div>
        )}
      </div>
    </div>
  );
}
