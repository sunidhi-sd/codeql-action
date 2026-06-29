import { useEffect, useRef, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { getTopic, getStreak, loadCode, saveCode, saveProgress } from "@/lib/api";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { ChevronLeft, Lightbulb, Eye, Save, CheckCircle2, Play } from "lucide-react";
import AITutor from "@/components/AITutor";
import { renderMarkdown } from "@/lib/md";
import { sanitize } from "@/lib/sanitize";
import { toast } from "sonner";

const DIFF_COLORS = {
  Easy: "bg-emerald-100 text-emerald-800 border-emerald-300",
  Medium: "bg-amber-100 text-amber-800 border-amber-300",
  Hard: "bg-red-100 text-red-800 border-red-300",
};

const Problem = () => {
  const { slug, idx } = useParams();
  const [topic, setTopic] = useState(null);
  const [problem, setProblem] = useState(null);
  const [code, setCode] = useState("");
  const [showHint, setShowHint] = useState(false);
  const [showSolution, setShowSolution] = useState(false);
  const [saving, setSaving] = useState(false);
  const debounceRef = useRef(null);

  useEffect(() => {
    (async () => {
      const t = await getTopic(slug);
      setTopic(t);
      const p = t.problems[Number(idx)];
      setProblem(p);
      try {
        const saved = await loadCode(slug, p.title);
        setCode(saved?.code || p.starter_code || "");
      } catch {
        setCode(p.starter_code || "");
      }
    })();
  }, [slug, idx]);

  // autosave debounce
  useEffect(() => {
    if (!problem) return;
    if (debounceRef.current) clearTimeout(debounceRef.current);
    debounceRef.current = setTimeout(() => {
      saveCode({ topic_slug: slug, problem_title: problem.title, code }).catch(() => {});
    }, 800);
  }, [code]);

  if (!topic || !problem) return <div className="p-10 text-sm font-mono text-zinc-500" data-testid="problem-loading">Loading…</div>;

  const markSolved = async () => {
    setSaving(true);
    try {
      await saveCode({ topic_slug: slug, problem_title: problem.title, code });
      await saveProgress({
        topic_slug: slug,
        kind: "problem",
        item_id: problem.title,
        code,
      });
      try {
        const s = await getStreak();
        if (s.current_streak > 0) {
          const flame = "\u{1F525}";
          toast.success(
            `Solved! ${flame} ${s.current_streak}-day streak${
              s.current_streak === s.longest_streak && s.current_streak > 1 ? " — new personal best!" : ""
            }`
          );
        } else {
          toast.success("Marked as solved");
        }
      } catch {
        toast.success("Marked as solved");
      }
    } finally {
      setSaving(false);
    }
  };

  const runMock = () => {
    toast.info("Use the AI tutor to walk through your solution. Live execution is disabled in MVP.");
  };

  const ctx = `Problem: ${problem.title} (${problem.difficulty}) from topic ${topic.title}.\n\nStatement:\n${problem.statement}`;

  return (
    <div className="max-w-7xl mx-auto px-4 lg:px-10 py-6">
      <Link to={`/topics/${slug}`} className="inline-flex items-center text-xs font-mono text-zinc-500 hover:text-zinc-950 mb-4" data-testid="back-to-topic">
        <ChevronLeft className="w-3.5 h-3.5 mr-1" /> back to {topic.title}
      </Link>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-0 border border-zinc-200">
        {/* LEFT: problem */}
        <div className="bg-white p-6 lg:p-8 lg:border-r lg:border-zinc-200" data-testid="problem-pane">
          <div className="flex items-center gap-3 mb-3 flex-wrap">
            <span className={`text-xs font-mono uppercase tracking-wider px-2 py-1 border ${DIFF_COLORS[problem.difficulty]}`}>
              {problem.difficulty}
            </span>
            <Badge variant="outline" className="rounded-sm font-mono text-[10px]">{topic.title}</Badge>
            {problem.companies?.length > 0 && (
              <div className="flex flex-wrap gap-1.5" data-testid="problem-companies">
                {problem.companies.map((c) => (
                  <span
                    key={c}
                    className="text-[10px] font-mono uppercase tracking-wider px-1.5 py-0.5 bg-klein text-white"
                  >
                    {c}
                  </span>
                ))}
              </div>
            )}
          </div>
          <h1 className="font-heading font-black text-3xl tracking-tighter" data-testid="problem-title">{problem.title}</h1>

          <div className="markdown mt-6" dangerouslySetInnerHTML={{ __html: sanitize(renderMarkdown(problem.statement)) }} />

          <div className="mt-8 space-y-3">
            <Button
              variant="outline"
              size="sm"
              data-testid="show-hint-btn"
              onClick={() => setShowHint((v) => !v)}
              className="rounded-sm border-zinc-300"
            >
              <Lightbulb className="w-4 h-4 mr-2" /> {showHint ? "Hide hint" : "Show hint"}
            </Button>
            {showHint && (
              <div className="bg-amber-50 border border-amber-300 p-4 text-sm" data-testid="hint-content">
                <strong className="text-amber-900">Hint:</strong> {problem.hint}
              </div>
            )}

            <Button
              variant="outline"
              size="sm"
              data-testid="show-solution-btn"
              onClick={() => setShowSolution((v) => !v)}
              className="rounded-sm border-zinc-300"
            >
              <Eye className="w-4 h-4 mr-2" /> {showSolution ? "Hide solution" : "Reveal solution"}
            </Button>
            {showSolution && (
              <pre className="terminal p-4 overflow-x-auto text-xs" data-testid="solution-content">
                <code>{problem.solution}</code>
              </pre>
            )}
          </div>
        </div>

        {/* RIGHT: editor (dark) */}
        <div className="bg-zinc-950 flex flex-col" data-testid="editor-pane">
          <div className="flex items-center justify-between px-4 py-3 border-b border-zinc-800 bg-zinc-900">
            <div className="flex items-center gap-2">
              <span className="w-2 h-2 bg-emerald-500" />
              <span className="text-xs font-mono text-zinc-300 uppercase tracking-wider">solution.py</span>
            </div>
            <div className="flex items-center gap-2">
              <Button
                size="sm"
                variant="ghost"
                onClick={runMock}
                data-testid="run-tests-btn"
                className="rounded-sm text-zinc-300 hover:text-white hover:bg-zinc-800 h-8"
              >
                <Play className="w-3.5 h-3.5 mr-1.5" /> Run
              </Button>
              <Button
                size="sm"
                onClick={markSolved}
                disabled={saving}
                data-testid="mark-solved-btn"
                className="rounded-sm bg-emerald-600 hover:bg-emerald-700 text-white h-8"
              >
                <CheckCircle2 className="w-3.5 h-3.5 mr-1.5" /> Mark solved
              </Button>
            </div>
          </div>
          <textarea
            data-testid="code-editor"
            value={code}
            onChange={(e) => setCode(e.target.value)}
            spellCheck={false}
            className="code-editor flex-1"
            placeholder="# your solution here"
          />
          <div className="px-4 py-2 border-t border-zinc-800 bg-zinc-900 text-[10px] font-mono text-zinc-500 flex items-center justify-between">
            <span>{code.split("\n").length} lines · auto-saved</span>
            <span className="flex items-center gap-1.5">
              <Save className="w-3 h-3" /> auto
            </span>
          </div>
        </div>
      </div>

      <AITutor context={ctx} />
    </div>
  );
};

export default Problem;
