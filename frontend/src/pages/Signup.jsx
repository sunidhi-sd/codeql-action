import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "@/context/AuthContext";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { toast } from "sonner";
import { Terminal } from "lucide-react";

const Signup = () => {
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [submitting, setSubmitting] = useState(false);
  const { signup } = useAuth();
  const nav = useNavigate();

  const submit = async (e) => {
    e.preventDefault();
    if (password.length < 6) {
      toast.error("Password must be at least 6 characters");
      return;
    }
    setSubmitting(true);
    try {
      await signup({ name, email, password });
      toast.success("Account created — start with Arrays!");
      nav("/dashboard");
    } catch (err) {
      toast.error(err.response?.data?.detail || "Signup failed");
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="min-h-screen grid lg:grid-cols-2">
      <div className="hidden lg:flex bg-zinc-950 text-white p-12 flex-col justify-between">
        <Link to="/" className="flex items-center gap-2" data-testid="signup-logo">
          <div className="w-8 h-8 bg-white flex items-center justify-center">
            <Terminal className="w-4 h-4 text-zinc-950" strokeWidth={2.5} />
          </div>
          <div className="font-heading font-black text-lg tracking-tighter">
            dsa<span className="text-klein">/</span>master
          </div>
        </Link>
        <div>
          <h2 className="font-heading text-4xl font-black tracking-tighter leading-tight">
            Free forever.<br />
            <span className="text-emerald-400">Built for SDET candidates.</span>
          </h2>
          <ul className="text-zinc-400 mt-6 space-y-2 text-sm">
            <li>• 14 topics, beginner to pro</li>
            <li>• In-browser code editor</li>
            <li>• Streaming AI tutor included</li>
            <li>• Progress tracking that&apos;s actually useful</li>
          </ul>
        </div>
        <div className="text-xs font-mono text-zinc-600">// no credit card · no spam</div>
      </div>

      <div className="flex items-center justify-center px-6 py-12">
        <div className="w-full max-w-sm">
          <h1 className="font-heading font-black text-3xl tracking-tighter">Create your account</h1>
          <p className="text-sm text-zinc-500 mt-1">Takes about 20 seconds.</p>

          <form onSubmit={submit} className="mt-8 space-y-5" data-testid="signup-form">
            <div>
              <Label htmlFor="name">Name</Label>
              <Input
                id="name"
                data-testid="signup-name-input"
                value={name}
                onChange={(e) => setName(e.target.value)}
                required
                className="mt-1.5 rounded-sm border-zinc-300 focus-visible:ring-klein"
                placeholder="Ada Lovelace"
              />
            </div>
            <div>
              <Label htmlFor="email">Email</Label>
              <Input
                id="email"
                type="email"
                data-testid="signup-email-input"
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
                data-testid="signup-password-input"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
                minLength={6}
                className="mt-1.5 rounded-sm border-zinc-300 focus-visible:ring-klein"
                placeholder="At least 6 characters"
              />
            </div>
            <Button
              type="submit"
              disabled={submitting}
              data-testid="signup-submit-btn"
              className="w-full h-11 rounded-sm bg-zinc-950 hover:bg-zinc-800 text-white"
            >
              {submitting ? "Creating account…" : "Create account"}
            </Button>
          </form>
          <p className="text-sm text-zinc-600 mt-6 text-center">
            Already registered?{" "}
            <Link to="/login" className="text-klein font-medium hover:underline" data-testid="signup-to-login-link">
              Log in
            </Link>
          </p>
        </div>
      </div>
    </div>
  );
};

export default Signup;
