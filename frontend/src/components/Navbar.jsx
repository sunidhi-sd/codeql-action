import { Link, NavLink, useNavigate } from "react-router-dom";
import { useAuth } from "@/context/AuthContext";
import { Button } from "@/components/ui/button";
import { LogOut, Terminal } from "lucide-react";

const Navbar = () => {
  const { user, logout } = useAuth();
  const nav = useNavigate();

  const linkClass = ({ isActive }) =>
    `text-sm font-medium tracking-wide transition-colors ${
      isActive ? "text-klein" : "text-zinc-700 hover:text-zinc-950"
    }`;

  return (
    <header
      data-testid="navbar"
      className="sticky top-0 z-50 w-full bg-white border-b border-zinc-200"
    >
      <div className="max-w-7xl mx-auto px-6 lg:px-10 h-16 flex items-center justify-between">
        <Link
          to={user ? "/dashboard" : "/"}
          data-testid="nav-home-logo"
          className="flex items-center gap-2 group"
        >
          <div className="w-8 h-8 bg-zinc-950 flex items-center justify-center">
            <Terminal className="w-4 h-4 text-white" strokeWidth={2.5} />
          </div>
          <div className="leading-tight">
            <div className="font-heading font-black text-lg tracking-tighter">dsa<span className="text-klein">/</span>master</div>
            <div className="text-[10px] font-mono uppercase tracking-[0.18em] text-zinc-500 -mt-1">sdet edition</div>
          </div>
        </Link>

        <nav className="hidden md:flex items-center gap-8">
          {user && (
            <>
              <NavLink to="/dashboard" data-testid="nav-dashboard" className={linkClass}>
                Dashboard
              </NavLink>
              <NavLink to="/topics" data-testid="nav-topics" className={linkClass}>
                Topics
              </NavLink>
              <NavLink to="/tutor" data-testid="nav-tutor" className={linkClass}>
                AI Tutor
              </NavLink>
            </>
          )}
        </nav>

        <div className="flex items-center gap-3">
          {user ? (
            <>
              <span className="hidden sm:inline text-xs font-mono text-zinc-500" data-testid="navbar-user-email">
                {user.email}
              </span>
              <Button
                data-testid="nav-logout-btn"
                variant="ghost"
                size="sm"
                onClick={() => {
                  logout();
                  nav("/");
                }}
                className="rounded-sm"
              >
                <LogOut className="w-4 h-4 mr-1" /> Sign out
              </Button>
            </>
          ) : (
            <>
              <Button
                asChild
                variant="ghost"
                size="sm"
                data-testid="nav-login-btn"
                className="rounded-sm"
              >
                <Link to="/login">Log in</Link>
              </Button>
              <Button
                asChild
                size="sm"
                data-testid="nav-signup-btn"
                className="rounded-sm bg-zinc-950 hover:bg-zinc-800 text-white"
              >
                <Link to="/signup">Get started</Link>
              </Button>
            </>
          )}
        </div>
      </div>
    </header>
  );
};

export default Navbar;
