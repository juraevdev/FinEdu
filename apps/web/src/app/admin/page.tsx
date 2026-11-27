"use client";

import { FormEvent, useEffect, useState } from "react";
import { AppShell } from "@/components/AppShell";
import { api, type User } from "@/lib/api";
import { useAuth } from "@/lib/auth";

export default function AdminPage() {
  const { token, user } = useAuth();
  const [users, setUsers] = useState<User[]>([]);
  const [audit, setAudit] = useState<Array<Record<string, unknown>>>([]);
  const [error, setError] = useState("");

  async function load() {
    if (!token) return;
    try {
      if (user?.role === "admin") setUsers(await api.users(token));
      setAudit(await api.audit(token));
    } catch (e) {
      setError(e instanceof Error ? e.message : "Xato");
    }
  }

  useEffect(() => {
    load();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [token, user?.role]);

  async function onCreate(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    if (!token) return;
    const fd = new FormData(e.currentTarget);
    try {
      await api.createUser(token, {
        email: fd.get("email"),
        full_name: fd.get("full_name"),
        password: fd.get("password"),
        role: fd.get("role"),
      });
      e.currentTarget.reset();
      await load();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Xato");
    }
  }

  return (
    <AppShell>
      <header className="mb-6">
        <h1 className="font-display text-3xl font-semibold">Admin va audit</h1>
        <p className="text-ink-700 mt-1">Foydalanuvchilar va o‘zgarmas jurnal</p>
      </header>

      {error ? <p className="text-danger mb-3">{error}</p> : null}

      {user?.role === "admin" ? (
        <>
          <form onSubmit={onCreate} className="panel p-4 mb-4 grid md:grid-cols-4 gap-3">
            <input name="full_name" className="field" placeholder="F.I.Sh." required />
            <input name="email" type="email" className="field" placeholder="Email" required />
            <input name="password" className="field" placeholder="Parol" required />
            <select name="role" className="field" defaultValue="accounting">
              <option value="executive">executive</option>
              <option value="accounting">accounting</option>
              <option value="registration">registration</option>
              <option value="admin">admin</option>
            </select>
            <div className="md:col-span-4">
              <button className="btn-primary" type="submit">
                Foydalanuvchi qo‘shish
              </button>
            </div>
          </form>

          <div className="panel overflow-x-auto mb-4">
            <table className="w-full text-sm">
              <thead className="text-left text-ink-700 border-b border-sand-100">
                <tr>
                  <th className="px-4 py-3">Ism</th>
                  <th className="px-4 py-3">Email</th>
                  <th className="px-4 py-3">Rol</th>
                </tr>
              </thead>
              <tbody>
                {users.map((u) => (
                  <tr key={u.id} className="border-b border-sand-100 last:border-0">
                    <td className="px-4 py-3">{u.full_name}</td>
                    <td className="px-4 py-3">{u.email}</td>
                    <td className="px-4 py-3">{u.role}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </>
      ) : null}

      <div className="panel overflow-x-auto">
        <table className="w-full text-sm">
          <thead className="text-left text-ink-700 border-b border-sand-100">
            <tr>
              <th className="px-4 py-3">Vaqt</th>
              <th className="px-4 py-3">Action</th>
              <th className="px-4 py-3">Entity</th>
              <th className="px-4 py-3">Details</th>
            </tr>
          </thead>
          <tbody>
            {audit.map((a) => (
              <tr key={String(a.id)} className="border-b border-sand-100 last:border-0">
                <td className="px-4 py-3">{String(a.created_at)}</td>
                <td className="px-4 py-3">{String(a.action)}</td>
                <td className="px-4 py-3">
                  {String(a.entity_type)} #{String(a.entity_id || "")}
                </td>
                <td className="px-4 py-3 max-w-md truncate">{String(a.details || "")}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </AppShell>
  );
}
