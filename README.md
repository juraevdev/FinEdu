# FinEdu AI ERP (MVP)

Institut moliyaviy boshqaruv, kontrakt nazorati va xarajatlar (Kontur A / Kontur B) platformasi.

- TZ: [`docs/erp/TZ-FinEdu-AI-ERP.md`](docs/erp/TZ-FinEdu-AI-ERP.md)
- MVP doirasi: [`docs/erp/mvp-scope.md`](docs/erp/mvp-scope.md)

## Stack

- **API:** FastAPI + PostgreSQL + SQLAlchemy
- **Web:** Next.js 15 + TypeScript + Tailwind
- **Infra:** Docker Compose

## Tezkor ishga tushirish (lokal, Docker ixtiyoriy)

### 1) API

```bash
cd apps/api
py -3.13 -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python -m app.seed
uvicorn app.main:app --reload --port 8000
```

> Python **3.13** tavsiya etiladi (3.15 da ba’zi paketlar hali build qilinmaydi).


Default DB: **SQLite** (`apps/api/finedu_erp.db`). Postgres uchun:

`set DATABASE_URL=postgresql+psycopg://finedu:finedu@localhost:5432/finedu_erp`

### 2) Web

```bash
cd apps/web
npm install
npm run dev
```

- Web: http://localhost:3001 (yoki `3000`, band bo‘lmasa)  
- API: http://127.0.0.1:8001 (default lokal) / docs: `/docs`  
- `NEXT_PUBLIC_API_URL` orqali API manzilini o‘zgartirish mumkin  

### Docker (agar o‘rnatilgan bo‘lsa)

```bash
docker compose up --build
```

### Demo akkauntlar

| Rol | Email | Parol |
|-----|-------|-------|
| Prorektor | `prorektor@finedu.uz` | `executive123` |
| Buxgalteriya | `buxgalter@finedu.uz` | `accounting123` |
| Registratsiya | `registrator@finedu.uz` | `registration123` |
| Admin | `admin@finedu.uz` | `admin123` |

### Namuna fayllar

- `samples/bank_statement_sample.csv` — to‘lovlar parseri uchun
- `samples/students_import_sample.csv` — talabalar importi uchun

## MVP qamrovi

Reyestr, bank ko‘chirma parseri, unmatched bog‘lash, Kontur B, dashboard, RBAC, audit.  
Webhook / AI / Telegram — Phase 2–3 (TZ ga qarang).
