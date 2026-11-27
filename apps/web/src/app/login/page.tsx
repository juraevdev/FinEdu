"use client";

import { FormEvent, useState } from "react";
import { useRouter } from "next/navigation";
import { useAuth } from "@/lib/auth";

const DEMOS = [
  ["prorektor@finedu.uz", "executive123", "Prorektor"],
  ["buxgalter@finedu.uz", "accounting123", "Buxgalteriya"],
  ["registrator@finedu.uz", "registration123", "Registratsiya"],
  ["admin@finedu.uz", "admin123", "Admin"],
];

export default function LoginPage() {
  const { login } = useAuth();
  const router = useRouter();
  const [email, setEmail] = useState("buxgalter@finedu.uz");
  const [password, setPassword] = useState("accounting123");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  async function onSubmit(e: FormEvent) {
    e.preventDefault();
    setBusy(true);
    setError("");
    try {
      await login(email, password);
      router.replace("/dashboard");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Kirish amalga oshmadi");
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="min-h-screen grid place-items-center p-4">
      <div className="w-full max-w-md panel p-6 md:p-8">
        <p className="font-display text-3xl font-semibold text-ink-950">FinEdu</p>
        <p className="mt-1 text-ink-700">Moliyaviy ERP · MVP kirish</p>

        <form className="mt-6 space-y-4" onSubmit={onSubmit}>
          <div>
            <label className="label" htmlFor="email">
              Email
            </label>
            <input
              id="email"
              className="field"
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              autoComplete="username"
              required
            />
          </div>
          <div>
            <label className="label" htmlFor="password">
              Parol
            </label>
            <input
              id="password"
              className="field"
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              autoComplete="current-password"
              required
            />
          </div>
          {error ? <p className="text-sm text-danger">{error}</p> : null}
          <button className="btn-primary w-full" disabled={busy} type="submit">
            {busy ? "Kirilmoqda…" : "Kirish"}
          </button>
        </form>

        <div className="mt-6 border-t border-sand-100 pt-4">
          <p className="text-xs uppercase tracking-wide text-ink-700 mb-2">Demo akkauntlar</p>
          <div className="space-y-2">
            {DEMOS.map(([mail, pass, label]) => (
              <button
                key={mail}
                type="button"
                className="w-full text-left min-h-11 px-3 rounded-xl hover:bg-sand-100"
                onClick={() => {
                  setEmail(mail);
                  setPassword(pass);
                }}
              >
                <span className="font-medium">{label}</span>
                <span className="block text-xs text-ink-700">{mail}</span>
              </button>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
