import { useEffect, useRef, useState } from "react";
import { Button } from "@/components/ui/button";
import { Bot, Send, Sparkles, User } from "lucide-react";
import { streamTutor, tutorHistory } from "@/lib/api";
import { renderMarkdown } from "@/lib/md";
import { sanitize } from "@/lib/sanitize";

const newId = () => `msg_${Date.now()}_${Math.random().toString(36).slice(2, 8)}`;

const sessionId = () => {
  let s = localStorage.getItem("tutor_sid");
  if (!s) {
    s = "sid_" + Math.random().toString(36).slice(2);
    localStorage.setItem("tutor_sid", s);
  }
  return s;
};

const TutorPage = () => {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [streaming, setStreaming] = useState(false);
  const scrollRef = useRef(null);

  useEffect(() => {
    tutorHistory(sessionId())
      .then((hist) => {
        if (hist?.length) {
          setMessages(hist.map((h) => ({ id: newId(), role: h.role, content: h.content })));
        } else {
          setMessages([
            {
              id: newId(),
              role: "assistant",
              content:
                "Welcome! I'm your DSA tutor. Try things like:\n\n- **Explain how binary search works**\n- **Give me a hint for the Two Sum problem**\n- **Why is my for-loop O(n²)?**\n- **Compare BFS and DFS for SDET interviews**",
            },
          ]);
        }
      })
      .catch(() =>
        setMessages([{ id: newId(), role: "assistant", content: "Hello! Ask anything about DSA." }])
      );
  }, []);

  useEffect(() => {
    if (scrollRef.current) scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
  }, [messages, streaming]);

  const send = async () => {
    const text = input.trim();
    if (!text || streaming) return;
    setInput("");
    setMessages((m) => [
      ...m,
      { id: newId(), role: "user", content: text },
      { id: newId(), role: "assistant", content: "" },
    ]);
    setStreaming(true);
    await streamTutor({
      sessionId: sessionId(),
      message: text,
      onToken: (tok) =>
        setMessages((m) => {
          const next = [...m];
          next[next.length - 1] = {
            ...next[next.length - 1],
            content: next[next.length - 1].content + tok,
          };
          return next;
        }),
      onDone: () => setStreaming(false),
      onError: (e) => {
        setMessages((m) => {
          const next = [...m];
          next[next.length - 1] = { id: next[next.length - 1].id, role: "assistant", content: `_Sorry — tutor error: ${e.message}_` };
          return next;
        });
        setStreaming(false);
      },
    });
  };

  return (
    <div className="max-w-4xl mx-auto px-6 lg:px-10 py-10">
      <div className="mb-6">
        <div className="text-[11px] font-mono uppercase tracking-[0.2em] text-zinc-500">— ai tutor</div>
        <h1 className="font-heading font-black text-4xl tracking-tighter mt-2 flex items-center gap-3">
          <Sparkles className="w-7 h-7 text-klein" /> Ask anything
        </h1>
        <p className="text-zinc-600 mt-1">
          Conversations are saved. Token-streamed answers from Claude — usually under 10 seconds.
        </p>
      </div>

      <div className="border border-zinc-200 bg-white flex flex-col h-[68vh]">
        <div ref={scrollRef} className="flex-1 overflow-y-auto p-5 space-y-4" data-testid="tutorpage-messages">
          {messages.map((m, i) => (
            <div key={m.id} className={`flex gap-3 ${m.role === "user" ? "justify-end" : ""}`}>
              {m.role === "assistant" && (
                <div className="w-8 h-8 shrink-0 bg-zinc-950 flex items-center justify-center">
                  <Bot className="w-4 h-4 text-white" />
                </div>
              )}
              <div
                className={`max-w-[80%] px-4 py-3 text-sm ${
                  m.role === "user" ? "bg-klein text-white" : "bg-zinc-50 text-zinc-900 border border-zinc-200"
                }`}
              >
                {m.role === "assistant" ? (
                  <div className="markdown" dangerouslySetInnerHTML={{ __html: sanitize(renderMarkdown(m.content || "")) }} />
                ) : (
                  m.content
                )}
                {streaming && i === messages.length - 1 && m.role === "assistant" && (
                  <span className="inline-flex gap-1 ml-1">
                    <span className="w-1 h-1 bg-zinc-500 animate-pulse-dot" />
                    <span className="w-1 h-1 bg-zinc-500 animate-pulse-dot" style={{ animationDelay: "0.2s" }} />
                    <span className="w-1 h-1 bg-zinc-500 animate-pulse-dot" style={{ animationDelay: "0.4s" }} />
                  </span>
                )}
              </div>
              {m.role === "user" && (
                <div className="w-8 h-8 shrink-0 bg-klein flex items-center justify-center">
                  <User className="w-4 h-4 text-white" />
                </div>
              )}
            </div>
          ))}
        </div>
        <div className="border-t border-zinc-200 p-3 flex items-end gap-2">
          <textarea
            data-testid="tutorpage-input"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === "Enter" && !e.shiftKey) {
                e.preventDefault();
                send();
              }
            }}
            placeholder="Ask about any DSA concept, complexity, or interview prep…"
            rows={2}
            className="flex-1 resize-none border border-zinc-300 rounded-sm px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-klein"
          />
          <Button
            onClick={send}
            disabled={streaming || !input.trim()}
            data-testid="tutorpage-send-btn"
            className="rounded-sm bg-zinc-950 hover:bg-zinc-800 text-white h-11"
          >
            <Send className="w-4 h-4" />
          </Button>
        </div>
      </div>
    </div>
  );
};

export default TutorPage;
