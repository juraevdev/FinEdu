"use client";

import { FormEvent, useState } from "react";
import { useRouter } from "next/navigation";
import { AppShell } from "@/components/AppShell";
import { api } from "@/lib/api";
import { useAuth } from "@/lib/auth";

export default function NewStudentPage() {
  const { token } = useAuth();
  const router = useRouter();
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  async function onSubmit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    if (!token) return;
    const fd = new FormData(e.currentTarget);
    setBusy(true);
    setError("");
    try {
      const created = await api.createStudent(token, {
        student_code: fd.get("student_code"),
        pinfl: fd.get("pinfl"),
        full_name: fd.get("full_name"),
        phone: fd.get("phone") || null,
        faculty: fd.get("faculty"),
        direction: fd.get("direction"),
        study_form: fd.get("study_form"),
        course: Number(fd.get("course")),
        group_name: fd.get("group_name"),
        contract_amount: fd.get("contract_amount"),
        discount_amount: fd.get("discount_amount") || "0",
        status: "new",
      });
      router.push(`/students/${created.id}`);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Saqlash xato");
    } finally {
      setBusy(false);
    }
  }

  return (
    <AppShell>
      <h1 className="font-display text-3xl font-semibold mb-6">Yangi talaba</h1>
      <form onSubmit={onSubmit} className="panel p-5 grid md:grid-cols-2 gap-4 max-w-3xl">
        {[
          ["student_code", "Talaba ID", "T-2001"],
          ["pinfl", "JSHSHIR (14)", "30101850123456"],
          ["full_name", "F.I.Sh.", "Familiya Ism"],
          ["phone", "Telefon", "+99890..."],
          ["faculty", "Fakultet", "Iqtisodiyot"],
          ["direction", "Yo‘nalish", "Moliya"],
          ["group_name", "Guruh", "210-24"],
          ["contract_amount", "Kontrakt summa", "10000000"],
          ["discount_amount", "Imtiyoz", "0"],
        ].map(([name, label, placeholder]) => (
          <div key={name}>
            <label className="label" htmlFor={name}>
              {label}
            </label>
            <input
              id={name}
              name={name}
              className="field"
              placeholder={placeholder}
              required={name !== "phone" && name !== "discount_amount"}
            />
          </div>
        ))}
        <div>
          <label className="label" htmlFor="study_form">
            Ta’lim shakli
          </label>
          <select id="study_form" name="study_form" className="field" defaultValue="daytime">
            <option value="daytime">Kunduzgi</option>
            <option value="evening">Kechki</option>
            <option value="correspondence">Sirtqi</option>
            <option value="remote">Masofaviy</option>
          </select>
        </div>
        <div>
          <label className="label" htmlFor="course">
            Kurs
          </label>
          <input id="course" name="course" type="number" min={1} max={6} defaultValue={1} className="field" required />
        </div>
        {error ? <p className="text-danger md:col-span-2">{error}</p> : null}
        <div className="md:col-span-2">
          <button className="btn-primary" disabled={busy} type="submit">
            {busy ? "Saqlanmoqda…" : "Saqlash"}
          </button>
        </div>
      </form>
    </AppShell>
  );
}
