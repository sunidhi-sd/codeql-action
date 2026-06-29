import { useEffect, useMemo, useState } from "react";
import { Link } from "react-router-dom";
import { useAuth } from "@/context/AuthContext";
import { getProgress, getStreak, listTopics } from "@/lib/api";
import { Badge } from "@/components/ui/badge";
import { Progress } from "@/components/ui/progress";
import * as Icons from "lucide-react";
import AITutor from "@/components/AITutor";

const LEVEL_COLORS = {
  Beginner: "bg-emerald-500",
  Intermediate: "bg-amber-500",
  Pro: "bg-klein",
};

const Dashboard = () => {
  const { user } = useAuth();
  const [topics, setTopics] = useState([]);
  const [summary, setSummary] = useState({});
  const [items, setItems] = useState([]);
  const [streak, setStreak] = useState({ current_streak: 0, longest_streak: 0, solved_today: false });

  useEffect(() => {
    listTopics().then(setTopics);
    getProgress().then((p) => {
      setSummary(p.summary || {});
      setItems(p.items || []);
    });
    getStreak().then(setStreak).catch(() => {});
  }, []);

  const grouped = useMemo(() => {
    const g = { Beginner: [], Intermediate: [], Pro: [] };
    topics.forEach((t) => g[t.level]?.push(t));
    return g;
  }, [topics]);

  const totals = useMemo(() => {
    let lessons = 0, problems = 0, quizCorrect = 0, quizTotal = 0;
    Object.values(summary).forEach((s) => {
      lessons += s.lessons || 0;
      problems += s.problems || 0;
      quizCorrect += s.quiz_correct || 0;
      quizTotal += s.quiz_total || 0;
    });
    const totalLessons = topics.reduce((a, t) => a + (t.lesson_count || 0), 0);
    const totalProblems = topics.reduce((a, t) => a + (t.problem_count || 0), 0);
    return { lessons, totalLessons, problems, totalProblems, quizCorrect, quizTotal };
  }, [summary, topics]);

  return (
    <div className="max-w-7xl mx-auto px-6 lg:px-10 py-10">
      {/* Header */}
      <div className="flex flex-wrap items-end justify-between gap-4 mb-10">
        <div>
          <div className="text-[11px] font-mono uppercase tracking-[0.2em] text-zinc-500">— dashboard</div>
          <h1 className="font-heading font-black text-4xl tracking-tighter mt-2" data-testid="dashboard-heading">
            Hi, {user?.name?.split(" ")[0]}.
          </h1>
          <p className="text-zinc-600 mt-1">Pick a topic to continue. Use the AI tutor anytime.</p>
        </div>
      </div>

      {/* Stats row */}
      <div className="grid grid-cols-2 md:grid-cols-5 border-l border-t border-zinc-200" data-testid="dashboard-stats">
        <StreakCell streak={streak} />
        <StatCell label="Lessons done" value={`${totals.lessons}/${totals.totalLessons}`} icon={<Icons.BookOpen className="w-4 h-4" />} />
        <StatCell label="Problems solved" value={`${totals.problems}/${totals.totalProblems}`} icon={<Icons.Code2 className="w-4 h-4" />} />
        <StatCell
          label="Quiz accuracy"
          value={totals.quizTotal ? `${Math.round((totals.quizCorrect / totals.quizTotal) * 100)}%` : "—"}
          icon={<Icons.Target className="w-4 h-4" />}
        />
        <StatCell label="Topics in plan" value={`${topics.length}`} icon={<Icons.LayoutGrid className="w-4 h-4" />} />
      </div>

      {/* Topic ladder by level */}
      {["Beginner", "Intermediate", "Pro"].map((level) => (
        <section key={level} className="mt-12">
          <div className="flex items-center gap-3 mb-4">
            <span className={`w-2.5 h-2.5 ${LEVEL_COLORS[level]}`} />
            <h2 className="font-heading font-bold text-xl tracking-tight">{level}</h2>
            <span className="text-xs font-mono text-zinc-500">
              {grouped[level]?.length || 0} topics
            </span>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-0 border-l border-t border-zinc-200">
            {grouped[level]?.map((t) => (
              <TopicCard
                key={t.slug}
                topic={t}
                progress={summary[t.slug]}
              />
            ))}
          </div>
        </section>
      ))}

      <AITutor />
    </div>
  );
};

const StatCell = ({ label, value, icon }) => (
  <div className="border-r border-b border-zinc-200 p-6 bg-white">
    <div className="flex items-center gap-2 text-zinc-500">{icon}<span className="text-[11px] font-mono uppercase tracking-[0.2em]">{label}</span></div>
    <div className="font-heading font-black text-3xl tracking-tighter mt-2">{value}</div>
  </div>
);

const StreakCell = ({ streak }) => {
  const n = streak.current_streak || 0;
  const alive = streak.solved_today;
  return (
    <div
      data-testid="streak-cell"
      className={`border-r border-b border-zinc-200 p-6 ${
        n > 0 ? "bg-gradient-to-br from-orange-50 to-amber-50" : "bg-white"
      }`}
    >
      <div className="flex items-center gap-2 text-zinc-500">
        <Icons.Flame className={`w-4 h-4 ${n > 0 ? "text-orange-500" : ""}`} />
        <span className="text-[11px] font-mono uppercase tracking-[0.2em]">Streak</span>
      </div>
      <div className="font-heading font-black text-3xl tracking-tighter mt-2 flex items-baseline gap-1.5" data-testid="streak-value">
        {n}
        <span className="text-xs font-mono font-normal text-zinc-500 tracking-normal">
          {n === 1 ? "day" : "days"}
        </span>
      </div>
      <div className="text-[10px] font-mono uppercase tracking-[0.15em] text-zinc-500 mt-1">
        {n === 0
          ? "solve one to start"
          : alive
          ? `best: ${streak.longest_streak}`
          : "solve today to keep it"}
      </div>
    </div>
  );
};

const TopicCard = ({ topic, progress }) => {
  const Icon = Icons[topic.icon] || Icons.Box;
  const totalItems = (topic.lesson_count || 0) + (topic.problem_count || 0) + (topic.quiz_count || 0);
  const done =
    (progress?.lessons || 0) +
    (progress?.problems || 0) +
    (progress?.quiz_total || 0);
  const pct = totalItems ? Math.round((done / totalItems) * 100) : 0;

  return (
    <Link
      to={`/topics/${topic.slug}`}
      data-testid={`topic-card-${topic.slug}`}
      className="group block border-r border-b border-zinc-200 p-6 bg-white hover:bg-zinc-50 transition-colors"
    >
      <div className="flex items-start justify-between mb-3">
        <div className="w-10 h-10 bg-zinc-950 text-white flex items-center justify-center group-hover:bg-klein transition-colors">
          <Icon className="w-5 h-5" />
        </div>
        <Badge variant="outline" className="rounded-sm font-mono text-[10px] uppercase tracking-wider">
          {topic.level}
        </Badge>
      </div>
      <h3 className="font-heading font-bold text-xl tracking-tight">{topic.title}</h3>
      <p className="text-sm text-zinc-600 mt-1 line-clamp-2">{topic.tagline}</p>
      <div className="mt-4">
        <div className="flex items-center justify-between text-[10px] font-mono uppercase tracking-[0.15em] text-zinc-500 mb-1.5">
          <span>{topic.lesson_count} lesson · {topic.problem_count} probs · {topic.quiz_count} quiz</span>
          <span>{pct}%</span>
        </div>
        <Progress value={pct} className="h-1 rounded-none" />
      </div>
    </Link>
  );
};

export default Dashboard;
