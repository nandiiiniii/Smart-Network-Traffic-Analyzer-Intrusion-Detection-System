import { FormEvent, useState } from "react";
import { Shield } from "lucide-react";
import { useNavigate } from "react-router-dom";

import { useAuth } from "../context/AuthContext";

export function LoginPage() {
  const { login } = useAuth();
  const navigate = useNavigate();
  const [email, setEmail] = useState("admin@example.com");
  const [password, setPassword] = useState("ChangeMe123!");
  const [error, setError] = useState<string | null>(null);

  async function submit(event: FormEvent) {
    event.preventDefault();
    setError(null);
    try {
      await login(email, password);
      navigate("/");
    } catch {
      setError("Login failed. Register a user through /api/v1/auth/register first.");
    }
  }

  return (
    <main className="flex min-h-screen items-center justify-center bg-slate-950 px-4 text-slate-100">
      <form onSubmit={submit} className="w-full max-w-md rounded-md border border-slate-800 bg-slate-900 p-6">
        <div className="flex items-center gap-3">
          <Shield className="h-8 w-8 text-cyan-300" />
          <div>
            <h1 className="text-xl font-semibold">SNTA-IDS Login</h1>
            <p className="text-sm text-slate-500">Secure analyst console</p>
          </div>
        </div>
        <label className="mt-6 block text-sm text-slate-300">
          Email
          <input className="mt-2 w-full rounded-md border border-slate-700 bg-slate-950 px-3 py-2" value={email} onChange={(event) => setEmail(event.target.value)} />
        </label>
        <label className="mt-4 block text-sm text-slate-300">
          Password
          <input className="mt-2 w-full rounded-md border border-slate-700 bg-slate-950 px-3 py-2" type="password" value={password} onChange={(event) => setPassword(event.target.value)} />
        </label>
        {error ? <p className="mt-4 rounded-md bg-red-500/10 p-3 text-sm text-red-200">{error}</p> : null}
        <button className="mt-6 w-full rounded-md bg-cyan-400 px-4 py-2 font-medium text-slate-950 hover:bg-cyan-300" type="submit">
          Sign in
        </button>
      </form>
    </main>
  );
}
