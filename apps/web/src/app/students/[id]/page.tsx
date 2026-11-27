"use client";

import { FormEvent, useEffect, useState } from "react";
import { useParams } from "next/navigation";
import { AppShell } from "@/components/AppShell";
import { api, money, type Student } from "@/lib/api";
import { useAuth } from "@/lib/auth";

export default function StudentDetailPage() {
  const params = useParams<{ id: string }>();
  const { token, user } = useAuth();
  const [student, setStudent] = useState<Student | null>(null);
  const [error, setError] = useState("");
  const canStatus = user?.role === "registration" || user?.role === "admin";

  async function load() {
    if (!token) return;
    try {
      setStudent(await api.student(token, Number(params.id)));
    } catch (e) {
      setError(e instanceof Error ? e.message : "Xato");
    }
  }

  useEffect(() => {
    load();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [token, params.id]);

  async function onStatus(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    if (!token || !student) return;
    const fd = new FormData(e.currentTarget);
    try {
      const updated = await api.updateStatus(token, student.id, {
        status: fd.get("status"),
        order_number: fd.get("order_number") || null,
        order_date: fd.get("order_date") || null,
        status_note: fd.get("status_note") || null,
      });
      setStudent(updated);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Status xato");
    }
  }

  return (
    <AppShell>
      {!student ? (
        <p>{error || "Yuklanmoqda…"}</p>
      ) : (
        <>
          <header className="mb-6">
            <h1 className="font-display text-3xl font-semibold">{student.full_name}</h1>
            <p className="text-ink-700 mt-1">
              {student.student_code} · JSHSHIR {student.pinfl_masked}
            </p>
          </header>

          <section className="grid md:grid-cols-2 gap-4 mb-4">
            <div className="panel p-5 space-y-2">
              <h2 className="font-display text-lg font-semibold">Profil</h2>
              <p>Fakultet: {student.faculty}</p>
              <p>Yo‘nalish: {student.direction}</p>
              <p>
                {student.course}-kurs · {student.group_name} · {student.study_form}
              </p>
              <p>Status: {student.status}</p>
              {student.order_number ? (
                <p>
                  Buyruq: {student.order_number} ({student.order_date})
                </p>
              ) : null}
            </div>
            <div className="panel p-5 space-y-2">
              <h2 className="font-display text-lg font-semibold">Moliyaviy karta</h2>
              <p>Kontrakt: {money(student.contract_amount)}</p>
              <p>Imtiyoz: {money(student.discount_amount)}</p>
              <p>Net: {money(student.finance.net_contract)}</p>
              <p>To‘langan: {money(student.finance.paid_total)}</p>
              <p className="font-semibold">Qarz: {money(student.finance.debt)}</p>
              <p>Foiz: {student.finance.payment_percent}%</p>
            </div>
          </section>

          {canStatus ? (
            <form onSubmit={onStatus} className="panel p-5 grid md:grid-cols-2 gap-3 max-w-3xl">
              <h2 className="font-display text-lg font-semibold md:col-span-2">Status o‘zgartirish</h2>
              <div>
                <label className="label" htmlFor="status">
                  Status
                </label>
                <select id="status" name="status" className="field" defaultValue={student.status}>
                  <option value="active">Faol</option>
                  <option value="new">Yangi</option>
                  <option value="expelled">Chetlatilgan</option>
                  <option value="academic_leave">Akademik ta’til</option>
                  <option value="restored">Tiklangan</option>
                </select>
              </div>
              <div>
                <label className="label" htmlFor="order_number">
                  Buyruq №
                </label>
                <input id="order_number" name="order_number" className="field" />
              </div>
              <div>
                <label className="label" htmlFor="order_date">
                  Buyruq sanasi
                </label>
                <input id="order_date" name="order_date" type="date" className="field" />
              </div>
              <div>
                <label className="label" htmlFor="status_note">
                  Izoh
                </label>
                <input id="status_note" name="status_note" className="field" />
              </div>
              {error ? <p className="text-danger md:col-span-2">{error}</p> : null}
              <div className="md:col-span-2">
                <button className="btn-primary" type="submit">
                  Yangilash
                </button>
              </div>
            </form>
          ) : null}
        </>
      )}
    </AppShell>
  );
}
