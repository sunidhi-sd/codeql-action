import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { getTopic, saveProgress } from "@/lib/api";
import { Button } from "@/components/ui/button";
import { Tabs, TabsList, TabsTrigger, TabsContent } from "@/components/ui/tabs";
import { Badge } from "@/components/ui/badge";
import { CheckCircle2, ChevronRight, Code2, BookOpen, ClipboardCheck } from "lucide-react";
import AITutor from "@/components/AITutor";
import { renderMarkdown } from "@/lib/md";
import { sanitize } from "@/lib/sanitize";
import { toast } from "sonner";

const DIFF_COLORS = {
  Easy: "bg-emerald-100 text-emerald-800 border-emerald-300",
  Medium: "bg-amber-100 text-amber-800 border-amber-300",
  Hard: "bg-red-100 text-red-800 border-red-300",
};

const TopicDetail = () => {
  const { slug } = useParams();
  const [topic, setTopic] = useState(null);
  const [quizState, setQuizState] = useState({}); // {idx: {selected, submitted}}

  useEffect(() => {
    getTopic(slug).then(setTopic);
  }, [slug]);

  if (!topic) {
    return <div className="p-10 text-sm font-mono text-zinc-500" data-testid="topic-loading">Loading topic…</div>;
  }

  const markLessonRead = async (lesson) => {
    await saveProgress({ topic_slug: slug, kind: "lesson", item_id: lesson.title });
    toast.success("Marked as read");
  };

  const submitQuiz = async (q, idx) => {
    const sel = quizState[idx]?.selected;
    if (sel === undefined) return;
    const correct = sel === q.answer;
    setQuizState((s) => ({ ...s, [idx]: { ...s[idx], submitted: true, correct } }));
    await saveProgress({
      topic_slug: slug,
      kind: "quiz",
      item_id: `${slug}-q${idx}`,
      correct,
    });
  };

  const ctx = `Topic: ${topic.title} (${topic.level}). Tagline: ${topic.tagline}`;

  return (
    <div className="max-w-6xl mx-auto px-6 lg:px-10 py-10">
      {/* breadcrumbs */}
      <div className="text-xs font-mono text-zinc-500 mb-4 flex items-center gap-1.5" data-testid="topic-breadcrumb">
        <Link to="/dashboard" className="hover:text-zinc-950">dashboard</Link>
        <ChevronRight className="w-3 h-3" />
        <Link to="/topics" className="hover:text-zinc-950">topics</Link>
        <ChevronRight className="w-3 h-3" />
        <span className="text-zinc-950">{topic.slug}</span>
      </div>

      <div className="flex items-start justify-between gap-6 mb-8">
        <div>
          <Badge variant="outline" className="rounded-sm font-mono text-[10px] uppercase tracking-wider mb-3">
            {topic.level}
          </Badge>
          <h1 className="font-heading font-black text-4xl sm:text-5xl tracking-tighter" data-testid="topic-title">
            {topic.title}
          </h1>
          <p className="text-zinc-600 mt-2 max-w-2xl">{topic.tagline}</p>
        </div>
      </div>

      <Tabs defaultValue="lessons" className="w-full">
        <TabsList className="rounded-none bg-transparent border-b border-zinc-200 p-0 h-auto w-full justify-start gap-6">
          <TabsTrigger
            value="lessons"
            data-testid="tab-lessons"
            className="rounded-none px-0 py-3 bg-transparent data-[state=active]:bg-transparent data-[state=active]:text-zinc-950 data-[state=active]:border-b-2 data-[state=active]:border-klein data-[state=active]:shadow-none text-zinc-500"
          >
            <BookOpen className="w-4 h-4 mr-2" /> Lessons ({topic.lessons.length})
          </TabsTrigger>
          <TabsTrigger
            value="practice"
            data-testid="tab-practice"
            className="rounded-none px-0 py-3 bg-transparent data-[state=active]:bg-transparent data-[state=active]:text-zinc-950 data-[state=active]:border-b-2 data-[state=active]:border-klein data-[state=active]:shadow-none text-zinc-500"
          >
            <Code2 className="w-4 h-4 mr-2" /> Practice ({topic.problems.length})
          </TabsTrigger>
          <TabsTrigger
            value="quiz"
            data-testid="tab-quiz"
            className="rounded-none px-0 py-3 bg-transparent data-[state=active]:bg-transparent data-[state=active]:text-zinc-950 data-[state=active]:border-b-2 data-[state=active]:border-klein data-[state=active]:shadow-none text-zinc-500"
          >
            <ClipboardCheck className="w-4 h-4 mr-2" /> Quiz ({topic.quiz.length})
          </TabsTrigger>
        </TabsList>

        {/* LESSONS */}
        <TabsContent value="lessons" className="mt-8 space-y-10">
          {topic.lessons.map((l, i) => (
            <article key={l.title} className="border border-zinc-200 bg-white p-6 lg:p-10" data-testid={`lesson-${i}`}>
              <div className="flex items-start justify-between mb-4">
                <div>
                  <div className="text-[11px] font-mono uppercase tracking-[0.2em] text-zinc-500">
                    Lesson {i + 1} · {l.duration}
                  </div>
                  <h2 className="font-heading font-bold text-2xl tracking-tight mt-1">{l.title}</h2>
                </div>
                <Button
                  size="sm"
                  variant="outline"
                  data-testid={`mark-lesson-read-${i}`}
                  onClick={() => markLessonRead(l)}
                  className="rounded-sm border-zinc-300"
                >
                  <CheckCircle2 className="w-4 h-4 mr-1.5" /> Mark as read
                </Button>
              </div>
              <div className="markdown" dangerouslySetInnerHTML={{ __html: sanitize(renderMarkdown(l.content)) }} />
              {l.code_example && (
                <pre className="terminal mt-4 p-4 overflow-x-auto">
                  <code>{l.code_example}</code>
                </pre>
              )}
            </article>
          ))}
        </TabsContent>

        {/* PRACTICE */}
        <TabsContent value="practice" className="mt-8 space-y-3">
          {topic.problems.map((p, i) => (
            <Link
              key={p.title}
              to={`/topics/${slug}/problem/${i}`}
              data-testid={`problem-link-${i}`}
              className="flex items-center justify-between p-5 border border-zinc-200 bg-white hover:bg-zinc-50 transition-colors group"
            >
              <div className="flex items-center gap-4 min-w-0">
                <span className="font-mono text-zinc-400 text-sm">{String(i + 1).padStart(2, "0")}</span>
                <div className="min-w-0">
                  <div className="font-heading font-bold text-lg tracking-tight">{p.title}</div>
                  <div className="text-xs text-zinc-500 mt-0.5 line-clamp-1 max-w-2xl">
                    {p.statement.split("\n")[0]}
                  </div>
                  {p.companies?.length > 0 && (
                    <div className="flex flex-wrap gap-1.5 mt-2" data-testid={`problem-companies-${i}`}>
                      {p.companies.map((c) => (
                        <span
                          key={c}
                          className="text-[10px] font-mono uppercase tracking-wider px-1.5 py-0.5 bg-zinc-100 border border-zinc-200 text-zinc-700"
                        >
                          {c}
                        </span>
                      ))}
                    </div>
                  )}
                </div>
              </div>
              <div className="flex items-center gap-4 shrink-0">
                <span className={`text-xs font-mono uppercase tracking-wider px-2 py-1 border ${DIFF_COLORS[p.difficulty]}`}>
                  {p.difficulty}
                </span>
                <ChevronRight className="w-4 h-4 text-zinc-400 group-hover:translate-x-1 transition-transform" />
              </div>
            </Link>
          ))}
        </TabsContent>

        {/* QUIZ */}
        <TabsContent value="quiz" className="mt-8 space-y-6">
          {topic.quiz.map((q, i) => {
            const st = quizState[i] || {};
            return (
              <div key={q.question} className="border border-zinc-200 bg-white p-6" data-testid={`quiz-q-${i}`}>
                <div className="text-[11px] font-mono uppercase tracking-[0.2em] text-zinc-500 mb-2">Question {i + 1}</div>
                <div className="font-heading font-bold text-lg tracking-tight mb-4">{q.question}</div>
                <div className="space-y-2">
                  {q.options.map((opt, oi) => {
                    const selected = st.selected === oi;
                    const showCorrect = st.submitted && oi === q.answer;
                    const showWrong = st.submitted && selected && oi !== q.answer;
                    return (
                      <button
                        key={opt}
                        onClick={() => !st.submitted && setQuizState((s) => ({ ...s, [i]: { ...s[i], selected: oi } }))}
                        disabled={st.submitted}
                        data-testid={`quiz-${i}-option-${oi}`}
                        className={`w-full text-left p-3 border transition-colors ${
                          showCorrect
                            ? "border-emerald-500 bg-emerald-50"
                            : showWrong
                            ? "border-red-500 bg-red-50"
                            : selected
                            ? "border-klein bg-blue-50"
                            : "border-zinc-200 hover:bg-zinc-50"
                        }`}
                      >
                        <span className="font-mono text-xs text-zinc-500 mr-3">{String.fromCharCode(65 + oi)}</span>
                        {opt}
                      </button>
                    );
                  })}
                </div>
                {!st.submitted ? (
                  <Button
                    size="sm"
                    onClick={() => submitQuiz(q, i)}
                    disabled={st.selected === undefined}
                    data-testid={`quiz-${i}-submit`}
                    className="mt-4 rounded-sm bg-zinc-950 hover:bg-zinc-800 text-white"
                  >
                    Submit answer
                  </Button>
                ) : (
                  <div className={`mt-4 p-3 text-sm ${st.correct ? "bg-emerald-50 text-emerald-900" : "bg-red-50 text-red-900"}`} data-testid={`quiz-${i}-explanation`}>
                    <strong>{st.correct ? "Correct! " : "Not quite. "}</strong>{q.explanation}
                  </div>
                )}
              </div>
            );
          })}
        </TabsContent>
      </Tabs>

      <AITutor context={ctx} />
    </div>
  );
};

export default TopicDetail;
