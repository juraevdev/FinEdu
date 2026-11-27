"use client";

import Link from "next/link";
import { usePathname, useRouter } from "next/navigation";
import { useEffect, type ReactNode } from "react";
import { useAuth } from "@/lib/auth";
import type { Role } from "@/lib/api";

const NAV: Array<{ href: string; label: string; roles: Role[] }> = [
  { href: "/dashboard", label: "Dashboard", roles: ["executive", "accounting", "registration", "admin"] },
  { href: "/students", label: "Talabalar", roles: ["executive", "accounting", "registration", "admin"] },
  { href: "/payments", label: "To‘lovlar", roles: ["executive", "accounting", "admin"] },
  { href: "/expenses", label: "Xarajatlar", roles: ["executive", "accounting", "admin"] },
  { href: "/admin", label: "Admin", roles: ["admin", "executive"] },
];

const ROLE_LABEL: Record<Role, string> = {
  executive: "Prorektor",
  accounting: "Buxgalteriya",
  registration: "Registratsiya",
  admin: "Admin",
};

export function AppShell({ children }: { children: ReactNode }) {
  const { user, loading, logout, token } = useAuth();
  const pathname = usePathname();
  const router = useRouter();

  useEffect(() => {
    if (!loading && !token) router.replace("/login");
  }, [loading, token, router]);

  if (loading || !user) {
    return (
      <div className="min-h-screen grid place-items-center text-ink-700">
        Yuklanmoqda…
      </div>
    );
  }

  const items = NAV.filter((n) => n.roles.includes(user.role));

  return (
    <div className="min-h-screen md:grid md:grid-cols-[240px_1fr]">
      <aside className="border-b md:border-b-0 md:border-r border-sand-100 bg-white/80 backdrop-blur-md md:min-h-screen p-4 md:p-5">
        <div className="mb-6">
          <p className="font-display text-xl font-semibold tracking-tight text-ink-950">FinEdu</p>
          <p className="text-sm text-ink-700">AI ERP · MVP</p>
        </div>
        <nav className="flex md:flex-col gap-1 overflow-x-auto pb-2 md:pb-0">
          {items.map((item) => {
            const active = pathname.startsWith(item.href);
            return (
              <Link
                key={item.href}
                href={item.href}
                className={`min-h-11 px-3 rounded-xl inline-flex items-center whitespace-nowrap ${
                  active ? "bg-ink-950 text-white" : "hover:bg-sand-100 text-ink-900"
                }`}
              >
                {item.label}
              </Link>
            );
          })}
        </nav>
        <div className="mt-6 pt-4 border-t border-sand-100">
          <p className="text-sm font-medium">{user.full_name}</p>
          <p className="text-xs text-ink-700 mb-3">{ROLE_LABEL[user.role]}</p>
          <button type="button" className="btn-ghost w-full justify-start" onClick={logout}>
            Chiqish
          </button>
        </div>
      </aside>
      <main className="p-4 md:p-8 max-w-6xl w-full">{children}</main>
    </div>
  );
}
