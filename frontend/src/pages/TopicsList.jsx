import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { listTopics } from "@/lib/api";
import { Badge } from "@/components/ui/badge";
import * as Icons from "lucide-react";
import AITutor from "@/components/AITutor";

const TopicsList = () => {
  const [topics, setTopics] = useState([]);
  useEffect(() => {
    listTopics().then(setTopics);
  }, []);

  return (
    <div className="max-w-7xl mx-auto px-6 lg:px-10 py-10">
      <div className="mb-8">
        <div className="text-[11px] font-mono uppercase tracking-[0.2em] text-zinc-500">— catalog</div>
        <h1 className="font-heading font-black text-4xl tracking-tighter mt-2">All topics</h1>
        <p className="text-zinc-600 mt-1">14 topics ordered from beginner to pro.</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-0 border-l border-t border-zinc-200" data-testid="topics-grid">
        {topics.map((t) => {
          const Icon = Icons[t.icon] || Icons.Box;
          return (
            <Link
              key={t.slug}
              to={`/topics/${t.slug}`}
              data-testid={`topiclist-card-${t.slug}`}
              className="group block border-r border-b border-zinc-200 p-6 bg-white hover:bg-zinc-50 transition-colors"
            >
              <div className="flex items-start justify-between mb-3">
                <div className="w-10 h-10 bg-zinc-950 text-white flex items-center justify-center group-hover:bg-klein transition-colors">
                  <Icon className="w-5 h-5" />
                </div>
                <Badge variant="outline" className="rounded-sm font-mono text-[10px] uppercase tracking-wider">
                  {t.level}
                </Badge>
              </div>
              <h3 className="font-heading font-bold text-xl tracking-tight">{t.title}</h3>
              <p className="text-sm text-zinc-600 mt-1">{t.tagline}</p>
              <div className="mt-4 text-[10px] font-mono uppercase tracking-[0.15em] text-zinc-500">
                {t.lesson_count} lesson · {t.problem_count} problems · {t.quiz_count} quiz
              </div>
            </Link>
          );
        })}
      </div>
      <AITutor />
    </div>
  );
};

export default TopicsList;
