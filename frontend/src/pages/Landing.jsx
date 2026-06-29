import { Link } from "react-router-dom";
import { Button } from "@/components/ui/button";
import { ArrowRight, BookOpen, Bot, Code2, Terminal, Trophy, CheckCircle2 } from "lucide-react";

const Landing = () => {
  return (
    <div className="bg-white text-zinc-950">
      {/* ============ HERO (Tetris asymmetric) ============ */}
      <section className="relative border-b border-zinc-200">
        <div className="dot-grid absolute inset-0 opacity-40 pointer-events-none" />
        <div className="relative max-w-7xl mx-auto px-6 lg:px-10 pt-20 pb-24 grid grid-cols-1 lg:grid-cols-12 gap-10">
          {/* Left big col */}
          <div className="lg:col-span-8 animate-fade-up">
            <div className="inline-flex items-center gap-2 px-3 py-1 border border-zinc-300 mb-8 bg-white">
              <span className="w-1.5 h-1.5 bg-klein" />
              <span className="text-[11px] font-mono uppercase tracking-[0.2em] text-zinc-600">
                Built for SDET interviews
              </span>
            </div>
            <h1 className="font-heading font-black text-5xl sm:text-6xl lg:text-7xl tracking-tighter leading-[0.95]">
              Master <span className="text-klein">DSA</span> like you mean<br />
              to land the offer.
            </h1>
            <p className="mt-8 max-w-xl text-lg leading-relaxed text-zinc-600">
              A focused, no-fluff platform that takes you from
              <span className="font-semibold text-zinc-950"> beginner </span>
              to <span className="font-semibold text-zinc-950">pro</span> — with
              lessons, in-browser practice, MCQ checks, and a streaming AI tutor
              that explains in plain English.
            </p>
            <div className="mt-10 flex flex-wrap items-center gap-4">
              <Button
                asChild
                size="lg"
                data-testid="hero-cta-start"
                className="rounded-sm h-12 px-7 bg-zinc-950 hover:bg-zinc-800 text-white"
              >
                <Link to="/signup">
                  Start learning free <ArrowRight className="w-4 h-4 ml-2" />
                </Link>
              </Button>
              <Button
                asChild
                size="lg"
                variant="outline"
                data-testid="hero-cta-login"
                className="rounded-sm h-12 px-7 border-zinc-300"
              >
                <Link to="/login">I already have an account</Link>
              </Button>
            </div>
            <div className="mt-10 flex flex-wrap items-center gap-x-6 gap-y-2 text-sm text-zinc-600">
              <span className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-klein" /> 14 topics</span>
              <span className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-klein" /> 30+ problems</span>
              <span className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-klein" /> Streaming AI tutor</span>
              <span className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-klein" /> Progress tracking</span>
            </div>
          </div>

          {/* Right terminal preview */}
          <div className="lg:col-span-4 self-end" data-testid="hero-terminal">
            <div className="terminal border border-zinc-800 p-5">
              <div className="flex gap-1.5 mb-3">
                <span className="w-2.5 h-2.5 rounded-full bg-red-500" />
                <span className="w-2.5 h-2.5 rounded-full bg-yellow-500" />
                <span className="w-2.5 h-2.5 rounded-full bg-green-500" />
              </div>
              <div><span className="prompt">$</span> dsa learn two-sum</div>
              <div className="text-zinc-500">→ topic: Arrays · Easy</div>
              <div className="mt-2"><span className="prompt">$</span> ai-tutor &quot;explain hint&quot;</div>
              <div className="text-zinc-300">
                <span className="text-klein">tutor:</span> use a hash map.
              </div>
              <div className="text-zinc-300 ml-12">for each n, check if</div>
              <div className="text-zinc-300 ml-12">(target − n) is seen.</div>
              <div className="text-zinc-300 ml-12">time O(n), space O(n).</div>
              <div className="mt-2"><span className="prompt">$</span> _<span className="inline-block w-2 h-4 bg-green-500 ml-1 animate-pulse" /></div>
            </div>
          </div>
        </div>
      </section>

      {/* ============ STATS strip ============ */}
      <section className="border-b border-zinc-200">
        <div className="max-w-7xl mx-auto grid grid-cols-2 md:grid-cols-4">
          {[
            { k: "Topics", v: "14" },
            { k: "Coding problems", v: "30+" },
            { k: "MCQ checks", v: "40+" },
            { k: "AI tutor", v: "Always-on" },
          ].map((s, i) => (
            <div
              key={s.k}
              className={`p-8 ${i < 3 ? "border-r border-zinc-200" : ""} ${i < 2 ? "border-b md:border-b-0 border-zinc-200" : ""}`}
            >
              <div className="font-heading font-black text-4xl tracking-tighter">{s.v}</div>
              <div className="text-xs font-mono uppercase tracking-[0.2em] text-zinc-500 mt-1">{s.k}</div>
            </div>
          ))}
        </div>
      </section>

      {/* ============ FEATURES (Tetris bento) ============ */}
      <section className="max-w-7xl mx-auto px-6 lg:px-10 py-20">
        <div className="mb-12 max-w-2xl">
          <div className="text-[11px] font-mono uppercase tracking-[0.2em] text-zinc-500">— what&apos;s inside</div>
          <h2 className="font-heading font-bold text-3xl sm:text-4xl mt-3 tracking-tight">
            Built the way SDETs actually learn.
          </h2>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-12 gap-0 border-l border-t border-zinc-200">
          {/* Feature 1 - tall */}
          <Feature
            cols="md:col-span-7"
            icon={<BookOpen className="w-5 h-5" />}
            kicker="01 / Curriculum"
            title="Beginner → Pro, one path"
            body="Arrays to Dynamic Programming, plus SDET-specific tracks on test patterns and complexity for tests. Each topic is a short lesson, a code-along problem, and a quick quiz."
          />
          <Feature
            cols="md:col-span-5"
            icon={<Bot className="w-5 h-5" />}
            kicker="02 / AI Tutor"
            title="Plain-English explanations"
            body="Stuck? Click the tutor. Token-streamed Claude replies that answer in 2–3 paragraphs with a complexity note."
          />
          <Feature
            cols="md:col-span-5"
            icon={<Code2 className="w-5 h-5" />}
            kicker="03 / Practice"
            title="In-browser code editor"
            body="Each problem ships with a starter, a hint, and a reference solution you can reveal when you're ready. Code is auto-saved per problem."
          />
          <Feature
            cols="md:col-span-7"
            icon={<Trophy className="w-5 h-5" />}
            kicker="04 / Progress"
            title="See exactly where you are"
            body="Per-topic completion of lessons, problems and quiz accuracy. No vanity streaks — just honest signal so you know what to study next."
          />
        </div>
      </section>

      {/* ============ Topic ladder preview ============ */}
      <section className="bg-zinc-50 border-t border-b border-zinc-200">
        <div className="max-w-7xl mx-auto px-6 lg:px-10 py-20">
          <div className="grid md:grid-cols-3 gap-8">
            <Ladder
              level="Beginner"
              color="bg-emerald-500"
              items={["Arrays", "Strings", "Hash Tables", "Stacks & Queues"]}
            />
            <Ladder
              level="Intermediate"
              color="bg-amber-500"
              items={["Linked Lists", "Recursion", "Trees & BSTs", "Sorting", "Searching"]}
            />
            <Ladder
              level="Pro"
              color="bg-klein"
              items={["Graphs", "Dynamic Programming", "Greedy", "SDET: Complexity", "SDET: Patterns"]}
            />
          </div>
        </div>
      </section>

      {/* ============ Final CTA ============ */}
      <section className="bg-zinc-950 text-white">
        <div className="max-w-7xl mx-auto px-6 lg:px-10 py-20 grid md:grid-cols-12 gap-10 items-center">
          <div className="md:col-span-8">
            <h2 className="font-heading font-black text-4xl sm:text-5xl tracking-tighter leading-tight">
              Stop bouncing between five tabs.<br />
              <span className="text-emerald-400">Start drilling DSA the right way.</span>
            </h2>
            <p className="text-zinc-400 mt-6 max-w-xl">
              Free to start. No credit card. The AI tutor is on the house.
            </p>
          </div>
          <div className="md:col-span-4 flex md:justify-end">
            <Button
              asChild
              size="lg"
              data-testid="final-cta-signup"
              className="rounded-sm h-14 px-8 bg-white text-zinc-950 hover:bg-zinc-200"
            >
              <Link to="/signup">
                Create my account <ArrowRight className="w-4 h-4 ml-2" />
              </Link>
            </Button>
          </div>
        </div>
      </section>

      <footer className="border-t border-zinc-200 py-8">
        <div className="max-w-7xl mx-auto px-6 lg:px-10 flex flex-col sm:flex-row items-center justify-between gap-3 text-xs font-mono text-zinc-500">
          <div className="flex items-center gap-2">
            <Terminal className="w-3.5 h-3.5" />
            <span>dsa/master · sdet edition</span>
          </div>
          <div>© 2026 — built for SDET candidates</div>
        </div>
      </footer>
    </div>
  );
};

const Feature = ({ cols, icon, kicker, title, body }) => (
  <div className={`${cols} border-r border-b border-zinc-200 p-8 lg:p-10 bg-white hover:bg-zinc-50 transition-colors`}>
    <div className="w-10 h-10 bg-zinc-950 text-white flex items-center justify-center mb-6">
      {icon}
    </div>
    <div className="text-[11px] font-mono uppercase tracking-[0.2em] text-zinc-500">{kicker}</div>
    <h3 className="font-heading font-bold text-2xl mt-2 tracking-tight">{title}</h3>
    <p className="text-zinc-600 mt-3 leading-relaxed text-base">{body}</p>
  </div>
);

const Ladder = ({ level, color, items }) => (
  <div className="bg-white border border-zinc-200 p-6">
    <div className="flex items-center gap-2 mb-4">
      <span className={`w-2.5 h-2.5 ${color}`} />
      <span className="text-[11px] font-mono uppercase tracking-[0.2em] text-zinc-500">{level}</span>
    </div>
    <ul className="space-y-2 font-heading">
      {items.map((it) => (
        <li key={it} className="text-lg font-semibold tracking-tight">
          {it}
        </li>
      ))}
    </ul>
  </div>
);

export default Landing;
