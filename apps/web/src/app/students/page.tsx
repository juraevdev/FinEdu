"use client";

import Link from "next/link";
import { FormEvent, useEffect, useState } from "react";
import { AppShell } from "@/components/AppShell";
import { api, money, type Student } from "@/lib/api";
import { useAuth } from "@/lib/auth";

const STATUS_UZ: Record<string, string> = {
  active: "Faol",
  new: "Yangi",
  expelled: "Chetlatilgan",
  academic_leave: "Akademik ta’til",
  restored: "Tiklangan",
};

export default function StudentsPage() {
  const { token, user } = useAuth();
  const [rows, setRows] = useState<Student[]>([]);
  const [q, setQ] = useState("");
  const [error, setError] = useState("");
  const [msg, setMsg] = useState("");
  const canEdit = user?.role === "registration" || user?.role === "admin";

  async function load(query = q) {
    if (!token) return;
    try {
      setRows(await api.students(token, query));
    } catch (e) {
      setError(e instanceof Error ? e.message : "Xato");
    }
  }

  useEffect(() => {
    load();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [token]);

  async function onImport(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    if (!token) return;
    const input = e.currentTarget.elements.namedItem("file") as HTMLInputElement;
    const file = input.files?.[0];
    if (!file) return;
    try {
      const res = await api.importStudents(token, file);
      setMsg(`Import: +${res.created}, o‘tkazib yuborildi ${res.skipped}`);
      await load();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Import xato");
    }
  }

  return (
    <AppShell>
      <header className="mb-6 flex flex-wrap items-end justify-between gap-3">
        <div>
          <h1 className="font-display text-3xl font-semibold">Talabalar reyestri</h1>
          <p className="text-ink-700 mt-1">Kontrakt, status va moliyaviy karta</p>
        </div>
        {canEdit ? (
          <Link href="/students/new" className="btn-primary">
            Yangi talaba
          </Link>
        ) : null}
      </header>

      <div className="panel p-4 mb-4 flex flex-wrap gap-3 items-end">
        <div className="flex-1 min-w-[200px]">
          <label className="label" htmlFor="q">
            Qidiruv
          </label>
          <input
            id="q"
            className="field"
            value={q}
            onChange={(e) => setQ(e.target.value)}
            placeholder="F.I.Sh., ID, guruh"
          />
        </div>
        <button type="button" className="btn-primary" onClick={() => load(q)}>
          Filtrlash
        </button>
        {canEdit ? (
          <form onSubmit={onImport} className="flex flex-wrap items-end gap-2">
            <div>
              <label className="label" htmlFor="file">
                CSV import
              </label>
              <input id="file" name="file" type="file" accept=".csv" className="field" />
            </div>
            <button type="submit" className="btn-ghost border border-sand-100">
              Yuklash
            </button>
          </form>
        ) : null}
      </div>

      {error ? <p className="text-danger mb-3">{error}</p> : null}
      {msg ? <p className="text-sea-600 mb-3">{msg}</p> : null}

      <div className="panel overflow-x-auto">
        <table className="w-full text-sm">
          <thead className="text-left text-ink-700 border-b border-sand-100">
            <tr>
              <th className="px-4 py-3 font-medium">Talaba</th>
              <th className="px-4 py-3 font-medium">Fakultet</th>
              <th className="px-4 py-3 font-medium">Status</th>
              <th className="px-4 py-3 font-medium">Qarz</th>
              <th className="px-4 py-3 font-medium" />
            </tr>
          </thead>
          <tbody>
            {rows.map((s) => (
              <tr key={s.id} className="border-b border-sand-100 last:border-0">
                <td className="px-4 py-3">
                  <p className="font-medium">{s.full_name}</p>
                  <p className="text-ink-700">
                    {s.student_code} · {s.group_name}
                  </p>
                </td>
                <td className="px-4 py-3">
                  {s.faculty}
                  <span className="block text-ink-700">
                    {s.course}-kurs · {s.study_form}
                  </span>
                </td>
                <td className="px-4 py-3">{STATUS_UZ[s.status] || s.status}</td>
                <td className="px-4 py-3">{money(s.finance.debt)}</td>
                <td className="px-4 py-3 text-right">
                  <Link className="btn-ghost" href={`/students/${s.id}`}>
                    Ochish
                  </Link>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
        {rows.length === 0 ? <p className="p-6 text-ink-700">Talaba topilmadi</p> : null}
      </div>
    </AppShell>
  );
}
