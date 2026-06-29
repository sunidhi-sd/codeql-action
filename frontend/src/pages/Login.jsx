import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "@/context/AuthContext";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { toast } from "sonner";
import { Terminal } from "lucide-react";

const Login = () => {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [submitting, setSubmitting] = useState(false);
  const { login } = useAuth();
  const nav = useNavigate();

  const submit = async (e) => {
    e.preventDefault();
    setSubmitting(true);
    try {
      await login(email, password);
      toast.success("Welcome back");
      nav("/dashboard");
    } catch (err) {
      toast.error(err.response?.data?.detail || "Login failed");
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="min-h-screen grid lg:grid-cols-2">
      {/* Left dark pane */}
      <div className="hidden lg:flex bg-zinc-950 text-white p-12 flex-col justify-between">
        <Link to="/" className="flex items-center gap-2" data-testid="login-logo">
          <div className="w-8 h-8 bg-white flex items-center justify-center">
            <Terminal className="w-4 h-4 text-zinc-950" strokeWidth={2.5} />
          </div>
          <div className="font-heading font-black text-lg tracking-tighter">
            dsa<span className="text-klein">/</span>master
          </div>
        </Link>
        <div>
          <h2 className="font-heading text-4xl font-black tracking-tighter leading-tight">
            Welcome back.<br />
            <span className="text-emerald-400">Pick up where you left off.</span>
          </h2>
          <p className="text-zinc-400 mt-4 max-w-md">
            Your progress, code attempts and tutor history are saved to your account.
          </p>
        </div>
        <div className="text-xs font-mono text-zinc-600">// auth via jwt · bcrypt-hashed passwords</div>
      </div>

      {/* Right form */}
      <div className="flex items-center justify-center px-6 py-12">
        <div className="w-full max-w-sm">
          <h1 className="font-heading font-black text-3xl tracking-tighter">Log in</h1>
          <p className="text-sm text-zinc-500 mt-1">Enter your credentials to continue.</p>

          <form onSubmit={submit} className="mt-8 space-y-5" data-testid="login-form">
            <div>
              <Label htmlFor="email">Email</Label>
              <Input
                id="email"
                type="email"
                data-testid="login-email-input"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                required
                className="mt-1.5 rounded-sm border-zinc-300 focus-visible:ring-klein"
                placeholder="you@example.com"
              />
            </div>
            <div>
              <Label htmlFor="password">Password</Label>
              <Input
                id="password"
                type="password"
                data-testid="login-password-input"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
                className="mt-1.5 rounded-sm border-zinc-300 focus-visible:ring-klein"
                placeholder="••••••"
              />
            </div>
            <Button
              type="submit"
              disabled={submitting}
              data-testid="login-submit-btn"
              className="w-full h-11 rounded-sm bg-zinc-950 hover:bg-zinc-800 text-white"
            >
              {submitting ? "Signing in…" : "Sign in"}
            </Button>
          </form>
          <p className="text-sm text-zinc-600 mt-6 text-center">
            No account?{" "}
            <Link to="/signup" className="text-klein font-medium hover:underline" data-testid="login-to-signup-link">
              Create one
            </Link>
          </p>
        </div>
      </div>
    </div>
  );
};

export default Login;
