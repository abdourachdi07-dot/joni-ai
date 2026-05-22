import { useState } from "react";


export default function App() {
  const [messages, setMessages] = useState([
    { role: "ai", text: "Hello, I am JONI AI 🤖" }
  ]);


  const [input, setInput] = useState("");


  function sendMessage() {
    if (!input.trim()) return;


    const newMessages = [
      ...messages,
      { role: "user", text: input },
      { role: "ai", text: "This is a simulated AI response 🚀" }
    ];


    setMessages(newMessages);
    setInput("");
  }


  return (
    <div style={{
      height: "100vh",
      background: "#0a0a0a",
      color: "white",
      display: "flex",
      flexDirection: "column",
      fontFamily: "Arial"
    }}>


      {/* HEADER */}
      <div style={{
        padding: 15,
        borderBottom: "1px solid #222",
        fontWeight: "bold"
      }}>
        JONI AI - AI OS
      </div>


      {/* CHAT AREA */}
      <div style={{
        flex: 1,
        padding: 20,
        overflowY: "auto"
      }}>
        {messages.map((m, i) => (
          <div key={i} style={{
            margin: "10px 0",
            textAlign: m.role === "user" ? "right" : "left"
          }}>
            <span style={{
              display: "inline-block",
              padding: "10px 15px",
              borderRadius: 10,
              background: m.role === "user" ? "#2563eb" : "#1f1f1f"
            }}>
              {m.text}
            </span>
          </div>
        ))}
      </div>


      {/* INPUT AREA */}
      <div style={{
        display: "flex",
        padding: 10,
        borderTop: "1px solid #222"
      }}>
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          style={{
            flex: 1,
            padding: 10,
            background: "#111",
            border: "1px solid #333",
            color: "white",
            borderRadius: 5
          }}
        />
        <button
          onClick={sendMessage}
          style={{
            marginLeft: 10,
            padding: "10px 20px",
            background: "#2563eb",
            color: "white",
            border: "none",
            borderRadius: 5
          }}
        >
          Send
        </button>
      </div>


    </div>
  );
}