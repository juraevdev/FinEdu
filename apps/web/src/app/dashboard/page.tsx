"use client";

import { useEffect, useState } from "react";
import { AppShell } from "@/components/AppShell";
import { api, money, type Dashboard } from "@/lib/api";
import { useAuth } from "@/lib/auth";

export default function DashboardPage() {
  const { token } = useAuth();
  const [data, setData] = useState<Dashboard | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    if (!token) return;
    api
      .dashboard(token)
      .then(setData)
      .catch((e) => setError(e.message));
  }, [token]);

  return (
    <AppShell>
      <header className="mb-6">
        <h1 className="font-display text-3xl font-semibold text-ink-950">Umumiy holat</h1>
        <p className="text-ink-700 mt-1">Faol kontraktlar, tushum va qarzdorlik kesimi</p>
      </header>

      {error ? <p className="text-danger mb-4">{error}</p> : null}

      {!data ? (
        <p className="text-ink-700">Ma’lumot yuklanmoqda…</p>
      ) : (
        <>
          <section className="grid sm:grid-cols-2 xl:grid-cols-4 gap-3 mb-6">
            {[
              ["Faol talabalar", String(data.active_students)],
              ["Net kontrakt", money(data.total_contract_net)],
              ["To‘langan", money(data.total_paid)],
              ["Faol qarz", money(data.total_active_debt)],
            ].map(([label, value]) => (
              <div key={label} className="panel p-4">
                <p className="text-sm text-ink-700">{label}</p>
                <p className="mt-2 font-display text-2xl font-semibold tracking-tight">{value}</p>
              </div>
            ))}
          </section>

          <section className="grid lg:grid-cols-[1.4fr_1fr] gap-4">
            <div className="panel p-4 md:p-5">
              <h2 className="font-display text-lg font-semibold mb-3">Fakultetlar bo‘yicha</h2>
              <div className="divide-y divide-sand-100">
                {data.by_faculty.map((row) => (
                  <div key={row.faculty} className="py-3 flex items-start justify-between gap-3">
                    <div>
                      <p className="font-medium">{row.faculty}</p>
                      <p className="text-sm text-ink-700">{row.students} talaba</p>
                    </div>
                    <div className="text-right text-sm">
                      <p>Qarz: {money(row.debt)}</p>
                      <p className="text-ink-700">To‘langan: {money(row.paid)}</p>
                    </div>
                  </div>
                ))}
                {data.by_faculty.length === 0 ? (
                  <p className="text-ink-700 py-6">Hali ma’lumot yo‘q</p>
                ) : null}
              </div>
            </div>

            <div className="panel p-4 md:p-5 space-y-4">
              <div>
                <p className="text-sm text-ink-700">To‘lov foizi</p>
                <p className="font-display text-3xl font-semibold">{data.payment_percent}%</p>
              </div>
              <div className="h-2 rounded-full bg-sand-100 overflow-hidden">
                <div
                  className="h-full bg-sea-600"
                  style={{ width: `${Math.min(100, data.payment_percent)}%` }}
                />
              </div>
              <div className="pt-2 border-t border-sand-100">
                <p className="text-sm text-ink-700">Noma’lum to‘lovlar</p>
                <p className="font-medium">
                  {data.unmatched_count} ta · {money(data.unmatched_amount)}
                </p>
              </div>
              <div>
                <p className="text-sm text-ink-700">Kontur B xarajatlar</p>
                <p className="font-medium">{money(data.expenses_month)}</p>
              </div>
            </div>
          </section>
        </>
      )}
    </AppShell>
  );
}
