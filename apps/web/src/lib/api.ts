const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8001";

export type Role = "executive" | "accounting" | "registration" | "admin";

export type User = {
  id: number;
  email: string;
  full_name: string;
  role: Role;
  is_active: boolean;
};

export type Student = {
  id: number;
  student_code: string;
  pinfl_masked: string;
  full_name: string;
  phone: string | null;
  faculty: string;
  direction: string;
  study_form: string;
  course: number;
  group_name: string;
  contract_amount: string;
  discount_amount: string;
  academic_year: string;
  status: string;
  order_number: string | null;
  order_date: string | null;
  finance: {
    net_contract: string;
    paid_total: string;
    debt: string;
    overpay: string;
    payment_percent: number;
    counts_in_active_debt: boolean;
  };
};

export type Payment = {
  id: number;
  student_id: number | null;
  student_name: string | null;
  amount: string;
  paid_at: string;
  source: string;
  status: string;
  purpose_raw: string | null;
  payer_name: string | null;
  external_tx_id: string | null;
  created_at: string;
};

export type Expense = {
  id: number;
  category_id: number;
  category_name: string | null;
  amount: string;
  expense_date: string;
  document_ref: string | null;
  department: string | null;
  note: string | null;
};

export type ExpenseCategory = {
  id: number;
  name: string;
  budget_limit: string;
  spent: string;
  is_active: boolean;
};

export type Dashboard = {
  active_students: number;
  total_contract_net: string;
  total_paid: string;
  total_active_debt: string;
  payment_percent: number;
  unmatched_count: number;
  unmatched_amount: string;
  expenses_month: string;
  by_faculty: Array<{
    faculty: string;
    students: number;
    debt: string;
    paid: string;
  }>;
};

function authHeaders(token?: string | null): HeadersInit {
  const headers: HeadersInit = {};
  if (token) headers.Authorization = `Bearer ${token}`;
  return headers;
}

async function request<T>(
  path: string,
  options: RequestInit = {},
  token?: string | null,
): Promise<T> {
  const res = await fetch(`${API_URL}${path}`, {
    ...options,
    headers: {
      ...authHeaders(token),
      ...(options.body instanceof FormData ? {} : { "Content-Type": "application/json" }),
      ...options.headers,
    },
  });
  if (!res.ok) {
    let detail = "Xatolik";
    try {
      const data = await res.json();
      detail = data.detail || detail;
    } catch {
      /* ignore */
    }
    throw new Error(typeof detail === "string" ? detail : JSON.stringify(detail));
  }
  if (res.status === 204) return undefined as T;
  return res.json();
}

export const api = {
  login: (email: string, password: string) =>
    request<{ access_token: string }>("/api/auth/login", {
      method: "POST",
      body: JSON.stringify({ email, password }),
    }),
  me: (token: string) => request<User>("/api/auth/me", {}, token),
  dashboard: (token: string) => request<Dashboard>("/api/dashboard/summary", {}, token),
  students: (token: string, q = "") =>
    request<Student[]>(`/api/students?limit=100${q ? `&q=${encodeURIComponent(q)}` : ""}`, {}, token),
  student: (token: string, id: number) => request<Student>(`/api/students/${id}`, {}, token),
  createStudent: (token: string, body: Record<string, unknown>) =>
    request<Student>("/api/students", { method: "POST", body: JSON.stringify(body) }, token),
  updateStatus: (token: string, id: number, body: Record<string, unknown>) =>
    request<Student>(`/api/students/${id}/status`, { method: "POST", body: JSON.stringify(body) }, token),
  importStudents: (token: string, file: File) => {
    const fd = new FormData();
    fd.append("file", file);
    return request<{ created: number; skipped: number; errors: string[] }>(
      "/api/students/import",
      { method: "POST", body: fd, headers: authHeaders(token) },
      token,
    );
  },
  payments: (token: string, status?: string) =>
    request<Payment[]>(
      `/api/payments?limit=100${status ? `&status=${status}` : ""}`,
      {},
      token,
    ),
  unmatched: (token: string) => request<Payment[]>("/api/payments/unmatched", {}, token),
  matchPayment: (token: string, paymentId: number, studentId: number) =>
    request<Payment>(
      `/api/payments/unmatched/${paymentId}/match`,
      { method: "POST", body: JSON.stringify({ student_id: studentId }) },
      token,
    ),
  importStatement: (token: string, file: File) => {
    const fd = new FormData();
    fd.append("file", file);
    return request<{ created: number; skipped: number; errors: string[] }>(
      "/api/payments/import-statement",
      { method: "POST", body: fd, headers: authHeaders(token) },
      token,
    );
  },
  expenses: (token: string) => request<Expense[]>("/api/expenses", {}, token),
  categories: (token: string) => request<ExpenseCategory[]>("/api/expenses/categories", {}, token),
  createExpense: (token: string, body: Record<string, unknown>) =>
    request<Expense>("/api/expenses", { method: "POST", body: JSON.stringify(body) }, token),
  users: (token: string) => request<User[]>("/api/admin/users", {}, token),
  createUser: (token: string, body: Record<string, unknown>) =>
    request<User>("/api/admin/users", { method: "POST", body: JSON.stringify(body) }, token),
  audit: (token: string) => request<Array<Record<string, unknown>>>("/api/admin/audit", {}, token),
};

export function money(v: string | number | undefined) {
  const n = Number(v || 0);
  return new Intl.NumberFormat("uz-UZ").format(n) + " so‘m";
}
