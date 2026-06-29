import { useEffect, useRef, useState } from "react";
import { Sheet, SheetContent, SheetHeader, SheetTitle, SheetTrigger } from "@/components/ui/sheet";
import { Button } from "@/components/ui/button";
import { Bot, Send, Sparkles, User } from "lucide-react";
import { streamTutor } from "@/lib/api";
import { renderMarkdown } from "@/lib/md";
import { sanitize } from "@/lib/sanitize";

const sessionId = () => {
  let s = localStorage.getItem("tutor_sid");
  if (!s) {
    s = "sid_" + Math.random().toString(36).slice(2);
    localStorage.setItem("tutor_sid", s);
  }
  return s;
};

const newId = () => `msg_${Date.now()}_${Math.random().toString(36).slice(2, 8)}`;

const AITutor = ({ context }) => {
  const [open, setOpen] = useState(false);
  const [messages, setMessages] = useState([
    {
      id: newId(),
      role: "assistant",
      content:
        "Hi! I'm your DSA tutor. Ask me to **explain a concept**, give **hints on a problem**, or walk through **time/space complexity**. I keep things simple — and SDET-relevant.",
    },
  ]);
  const [input, setInput] = useState("");
  const [streaming, setStreaming] = useState(false);
  const scrollRef = useRef(null);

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
      context: context || null,
      onToken: (tok) => {
        setMessages((m) => {
          const next = [...m];
          next[next.length - 1] = { ...next[next.length - 1], content: next[next.length - 1].content + tok };
          return next;
        });
      },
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

  const suggestions = [
    "Explain Big-O like I'm new",
    "Hint for two sum",
    "Difference between BFS and DFS",
    "Why is quicksort O(n²) worst case?",
  ];

  return (
    <Sheet open={open} onOpenChange={setOpen}>
      <SheetTrigger asChild>
        <Button
          data-testid="open-tutor-btn"
          className="fixed bottom-6 left-6 z-[60] h-14 px-5 rounded-sm bg-klein hover:bg-klein-hover text-white shadow-lg"
        >
          <Sparkles className="w-4 h-4 mr-2" /> Ask AI Tutor
        </Button>
      </SheetTrigger>
      <SheetContent
        side="right"
        className="w-full sm:max-w-md p-0 flex flex-col rounded-none bg-white"
        data-testid="tutor-panel"
      >
        <SheetHeader className="px-5 py-4 border-b border-zinc-200">
          <SheetTitle className="font-heading text-lg flex items-center gap-2">
            <Bot className="w-5 h-5 text-klein" /> AI Tutor
          </SheetTitle>
          <p className="text-xs font-mono uppercase tracking-[0.18em] text-zinc-500 mt-1">
            powered by claude · streaming
          </p>
        </SheetHeader>

        <div ref={scrollRef} className="flex-1 overflow-y-auto px-5 py-4 space-y-4" data-testid="tutor-messages">
          {messages.map((m, i) => (
            <div key={m.id} className={`flex gap-2 ${m.role === "user" ? "justify-end" : ""}`}>
              {m.role === "assistant" && (
                <div className="w-7 h-7 shrink-0 bg-zinc-950 flex items-center justify-center">
                  <Bot className="w-4 h-4 text-white" />
                </div>
              )}
              <div
                className={`max-w-[85%] px-3 py-2 text-sm ${
                  m.role === "user" ? "bg-klein text-white" : "bg-zinc-100 text-zinc-900"
                }`}
              >
                {m.role === "assistant" ? (
                  <div
                    className="markdown text-sm [&_p]:mb-2 [&_h3]:text-base [&_h3]:mt-2"
                    dangerouslySetInnerHTML={{ __html: sanitize(renderMarkdown(m.content || "")) }}
                  />
                ) : (
                  <span>{m.content}</span>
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
                <div className="w-7 h-7 shrink-0 bg-klein flex items-center justify-center">
                  <User className="w-4 h-4 text-white" />
                </div>
              )}
            </div>
          ))}
        </div>

        {messages.length <= 1 && (
          <div className="px-5 pb-3 flex flex-wrap gap-2">
            {suggestions.map((s) => (
              <button
                key={s}
                onClick={() => setInput(s)}
                data-testid={`tutor-suggest-${s.replace(/\s/g, "-").toLowerCase()}`}
                className="text-xs px-2 py-1 border border-zinc-200 hover:bg-zinc-50 transition-colors"
              >
                {s}
              </button>
            ))}
          </div>
        )}

        <div className="border-t border-zinc-200 p-3 flex items-end gap-2">
          <textarea
            data-testid="tutor-input"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === "Enter" && !e.shiftKey) {
                e.preventDefault();
                send();
              }
            }}
            placeholder="Ask about any DSA concept…"
            rows={2}
            className="flex-1 resize-none border border-zinc-300 rounded-sm px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-klein"
          />
          <Button
            data-testid="tutor-send-btn"
            onClick={send}
            disabled={streaming || !input.trim()}
            className="rounded-sm bg-zinc-950 hover:bg-zinc-800 text-white h-10"
          >
            <Send className="w-4 h-4" />
          </Button>
        </div>
      </SheetContent>
    </Sheet>
  );
};

export default AITutor;
