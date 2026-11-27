"use client";

import { FormEvent, useEffect, useState } from "react";
import { AppShell } from "@/components/AppShell";
import { api, money, type Payment, type Student } from "@/lib/api";
import { useAuth } from "@/lib/auth";

export default function PaymentsPage() {
  const { token, user } = useAuth();
  const [payments, setPayments] = useState<Payment[]>([]);
  const [unmatched, setUnmatched] = useState<Payment[]>([]);
  const [students, setStudents] = useState<Student[]>([]);
  const [msg, setMsg] = useState("");
  const [error, setError] = useState("");
  const canEdit = user?.role === "accounting" || user?.role === "admin";

  async function load() {
    if (!token) return;
    const [p, u, s] = await Promise.all([
      api.payments(token),
      api.unmatched(token),
      api.students(token),
    ]);
    setPayments(p);
    setUnmatched(u);
    setStudents(s);
  }

  useEffect(() => {
    load().catch((e) => setError(e.message));
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [token]);

  async function onImport(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    if (!token) return;
    const input = e.currentTarget.elements.namedItem("file") as HTMLInputElement;
    const file = input.files?.[0];
    if (!file) return;
    try {
      const res = await api.importStatement(token, file);
      setMsg(`Ko‘chirma: +${res.created}, dublikat ${res.skipped}`);
      await load();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Import xato");
    }
  }

  async function match(paymentId: number, studentId: number) {
    if (!token) return;
    try {
      await api.matchPayment(token, paymentId, studentId);
      setMsg(`To‘lov #${paymentId} bog‘landi`);
      await load();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Bog‘lash xato");
    }
  }

  return (
    <AppShell>
      <header className="mb-6">
        <h1 className="font-display text-3xl font-semibold">To‘lovlar</h1>
        <p className="text-ink-700 mt-1">Bank ko‘chirma parseri va noma’lum tushumlar</p>
      </header>

      {canEdit ? (
        <form onSubmit={onImport} className="panel p-4 mb-4 flex flex-wrap gap-3 items-end">
          <div>
            <label className="label" htmlFor="file">
              Ko‘chirma (.csv / .xlsx)
            </label>
            <input id="file" name="file" type="file" accept=".csv,.xlsx" className="field" required />
          </div>
          <button className="btn-primary" type="submit">
            Yuklash va parse
          </button>
        </form>
      ) : null}

      {error ? <p className="text-danger mb-3">{error}</p> : null}
      {msg ? <p className="text-sea-600 mb-3">{msg}</p> : null}

      <section className="panel p-4 md:p-5 mb-4">
        <h2 className="font-display text-lg font-semibold mb-3">
          Noma’lum to‘lovlar ({unmatched.length})
        </h2>
        <div className="space-y-3">
          {unmatched.map((p) => (
            <div key={p.id} className="border border-sand-100 rounded-xl p-3 flex flex-wrap gap-3 justify-between">
              <div>
                <p className="font-medium">{money(p.amount)}</p>
                <p className="text-sm text-ink-700">
                  {p.paid_at} · {p.payer_name || "—"}
                </p>
                <p className="text-sm">{p.purpose_raw}</p>
              </div>
              {canEdit ? (
                <div className="flex items-center gap-2">
                  <select
                    id={`match-${p.id}`}
                    className="field min-w-[220px]"
                    defaultValue=""
                    onChange={(e) => {
                      const sid = Number(e.target.value);
                      if (sid) match(p.id, sid);
                    }}
                  >
                    <option value="" disabled>
                      Talabani tanlang
                    </option>
                    {students.map((s) => (
                      <option key={s.id} value={s.id}>
                        {s.full_name} ({s.student_code})
                      </option>
                    ))}
                  </select>
                </div>
              ) : null}
            </div>
          ))}
          {unmatched.length === 0 ? <p className="text-ink-700">Karantin bo‘sh</p> : null}
        </div>
      </section>

      <section className="panel overflow-x-auto">
        <table className="w-full text-sm">
          <thead className="text-left text-ink-700 border-b border-sand-100">
            <tr>
              <th className="px-4 py-3">Sana</th>
              <th className="px-4 py-3">Summa</th>
              <th className="px-4 py-3">Manba</th>
              <th className="px-4 py-3">Status</th>
              <th className="px-4 py-3">Talaba</th>
            </tr>
          </thead>
          <tbody>
            {payments.map((p) => (
              <tr key={p.id} className="border-b border-sand-100 last:border-0">
                <td className="px-4 py-3">{p.paid_at}</td>
                <td className="px-4 py-3">{money(p.amount)}</td>
                <td className="px-4 py-3">{p.source}</td>
                <td className="px-4 py-3">{p.status}</td>
                <td className="px-4 py-3">{p.student_name || "—"}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>
    </AppShell>
  );
}
