"use client";

import { FormEvent, useEffect, useState } from "react";
import { AppShell } from "@/components/AppShell";
import { api, money, type Expense, type ExpenseCategory } from "@/lib/api";
import { useAuth } from "@/lib/auth";

export default function ExpensesPage() {
  const { token, user } = useAuth();
  const [rows, setRows] = useState<Expense[]>([]);
  const [cats, setCats] = useState<ExpenseCategory[]>([]);
  const [error, setError] = useState("");
  const canEdit = user?.role === "accounting" || user?.role === "admin";

  async function load() {
    if (!token) return;
    const [e, c] = await Promise.all([api.expenses(token), api.categories(token)]);
    setRows(e);
    setCats(c);
  }

  useEffect(() => {
    load().catch((err) => setError(err.message));
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [token]);

  async function onCreate(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    if (!token) return;
    const fd = new FormData(e.currentTarget);
    try {
      await api.createExpense(token, {
        category_id: Number(fd.get("category_id")),
        amount: fd.get("amount"),
        expense_date: fd.get("expense_date"),
        document_ref: fd.get("document_ref") || null,
        department: fd.get("department") || null,
        note: fd.get("note") || null,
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
        <h1 className="font-display text-3xl font-semibold">Institut xarajatlari</h1>
        <p className="text-ink-700 mt-1">Kontur B — kontrakt bazasidan alohida</p>
      </header>

      <section className="grid md:grid-cols-3 gap-3 mb-4">
        {cats.map((c) => {
          const spent = Number(c.spent);
          const limit = Number(c.budget_limit) || 1;
          const pct = Math.min(100, (spent / limit) * 100);
          return (
            <div key={c.id} className="panel p-4">
              <p className="font-medium">{c.name}</p>
              <p className="text-sm text-ink-700 mt-1">
                {money(c.spent)} / {money(c.budget_limit)}
              </p>
              <div className="mt-3 h-2 rounded-full bg-sand-100 overflow-hidden">
                <div className="h-full bg-ink-800" style={{ width: `${pct}%` }} />
              </div>
            </div>
          );
        })}
      </section>

      {canEdit ? (
        <form onSubmit={onCreate} className="panel p-4 mb-4 grid md:grid-cols-3 gap-3">
          <div>
            <label className="label" htmlFor="category_id">
              Kategoriya
            </label>
            <select id="category_id" name="category_id" className="field" required>
              {cats.map((c) => (
                <option key={c.id} value={c.id}>
                  {c.name}
                </option>
              ))}
            </select>
          </div>
          <div>
            <label className="label" htmlFor="amount">
              Summa
            </label>
            <input id="amount" name="amount" className="field" required />
          </div>
          <div>
            <label className="label" htmlFor="expense_date">
              Sana
            </label>
            <input id="expense_date" name="expense_date" type="date" className="field" required />
          </div>
          <div>
            <label className="label" htmlFor="document_ref">
              Asos hujjat
            </label>
            <input id="document_ref" name="document_ref" className="field" />
          </div>
          <div>
            <label className="label" htmlFor="department">
              Bo‘lim
            </label>
            <input id="department" name="department" className="field" />
          </div>
          <div>
            <label className="label" htmlFor="note">
              Izoh
            </label>
            <input id="note" name="note" className="field" />
          </div>
          <div className="md:col-span-3">
            <button className="btn-primary" type="submit">
              Xarajat qo‘shish
            </button>
          </div>
        </form>
      ) : null}

      {error ? <p className="text-danger mb-3">{error}</p> : null}

      <div className="panel overflow-x-auto">
        <table className="w-full text-sm">
          <thead className="text-left text-ink-700 border-b border-sand-100">
            <tr>
              <th className="px-4 py-3">Sana</th>
              <th className="px-4 py-3">Kategoriya</th>
              <th className="px-4 py-3">Summa</th>
              <th className="px-4 py-3">Asos</th>
              <th className="px-4 py-3">Izoh</th>
            </tr>
          </thead>
          <tbody>
            {rows.map((r) => (
              <tr key={r.id} className="border-b border-sand-100 last:border-0">
                <td className="px-4 py-3">{r.expense_date}</td>
                <td className="px-4 py-3">{r.category_name}</td>
                <td className="px-4 py-3">{money(r.amount)}</td>
                <td className="px-4 py-3">{r.document_ref || "—"}</td>
                <td className="px-4 py-3">{r.note || "—"}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </AppShell>
  );
}
