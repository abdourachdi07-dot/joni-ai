import { useState, useRef, useEffect } from "react";
import axios from "axios";


export default function App() {
  const [input, setInput] = useState("");
  const [messages, setMessages] = useState([]);
  const chatRef = useRef(null);


  // auto scroll
  useEffect(() => {
    chatRef.current?.scrollTo({
      top: chatRef.current.scrollHeight,
      behavior: "smooth",
    });
  }, [messages]);


  const sendMessage = async () => {
    if (!input.trim()) return;


    const userText = input;


    const newUserMessage = {
      role: "user",
      text: userText,
    };


    const history = [...messages, newUserMessage];


    setMessages(history);
    setInput("");


    try {
      const res = await axios.post("http://127.0.0.1:8000/chat", {
        messages: history,
      });


      const botText = res.data.response;


      // placeholder bot message
      setMessages((prev) => [
        ...prev,
        { role: "bot", text: "" },
      ]);


      let current = "";


      for (let i = 0; i < botText.length; i++) {
        current += botText[i];


        setMessages((prev) => {
          const copy = [...prev];
          copy[copy.length - 1] = {
            role: "bot",
            text: current,
          };
          return copy;
        });


        await new Promise((r) => setTimeout(r, 10));
      }


    } catch (err) {
      setMessages((prev) => [
        ...prev,
        {
          role: "bot",
          text: "❌ Server error (backend not responding)",
        },
      ]);
    }
  };


  return (
    <div className="h-screen flex flex-col bg-[#212121] text-[#ececec]">


      {/* HEADER */}
      <header className="h-12 flex justify-end items-center px-6 border-b border-[#2f2f2f] text-sm">
        <button className="hover:underline">Log in</button>
        <button className="ml-4 border border-[#ececec] px-3 py-1 rounded-md hover:bg-[#383838] transition">
          Sign up
        </button>
      </header>


      {/* CHAT AREA */}
      <main
        ref={chatRef}
        className="flex-1 overflow-y-auto px-4 md:px-20 lg:px-40 py-6 flex justify-center"
      >
        <div className="w-full max-w-3xl space-y-4">


          {messages.length === 0 && (
            <div className="h-[60vh] flex items-center justify-center text-[#6b7280] text-2xl font-semibold text-center">
              What can I help with?
            </div>
          )}


          {messages.map((msg, i) => (
            <div
              key={i}
              className={`flex ${
                msg.role === "user" ? "justify-end" : "justify-start"
              }`}
            >
              <div
                className={`px-4 py-3 rounded-2xl text-sm max-w-[80%] whitespace-pre-wrap leading-relaxed shadow-md
                ${
                  msg.role === "user"
                    ? "bg-blue-500 text-white rounded-br-md"
                    : "bg-[#2f2f2f] text-[#ececec] rounded-bl-md"
                }`}
              >
                {msg.text}
              </div>
            </div>
          ))}
        </div>
      </main>


      {/* INPUT AREA */}
      <footer className="p-4 flex justify-center border-t border-[#2f2f2f]">
        <div className="w-full max-w-3xl flex items-end gap-2 bg-[#2f2f2f] border border-[#4a4a4a] rounded-2xl p-3">


          <textarea
            className="flex-1 bg-transparent outline-none resize-none text-sm text-white placeholder-gray-500"
            placeholder="Ask anything..."
            rows={1}
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === "Enter" && !e.shiftKey) {
                e.preventDefault();
                sendMessage();
              }
            }}
          />


          <button
            onClick={sendMessage}
            className="bg-blue-500 hover:bg-blue-400 text-white px-4 py-2 rounded-xl text-sm font-medium transition"
          >
            Send
          </button>


        </div>
      </footer>


    </div>
  );
}