# Rollar va ruxsatlar (RBAC)

## Tizim rollari

| Rol | Tavsif |
|-----|--------|
| `admin` | Institut bo‘ylab boshqaruv |
| `instructor` | Kurs yaratish/o‘qitish (CourseStaff orqali aniqlanadi) |
| `ta` | Cheklangan baholash / yordam |
| `student` | O‘qish va topshirish |
| `dean` | Fakultet overview (P2) |
| `dept_head` | Kafedra overview (P2) |

> Amalda `instructor`/`ta` ko‘pincha **kurs kontekstida** beriladi. `admin` global.

## Ruxsat kalitlari (namuna)

Format: `resource:action`

- `user:manage`
- `faculty:manage` / `department:manage` / `group:manage` / `term:manage`
- `course:create` / `course:update` / `course:publish` / `course:view`
- `content:manage` / `content:view`
- `assignment:manage` / `assignment:submit` / `assignment:grade`
- `quiz:manage` / `quiz:attempt` / `quiz:grade`
- `gradebook:view_own` / `gradebook:view_course` / `gradebook:edit`
- `notification:view`
- `report:view_faculty` (P2)

## Matritsa (P0 rollar)

| Ruxsat | Admin | Instructor (kurs) | TA (kurs) | Student (enrolled) |
|--------|:-----:|:-----------------:|:---------:|:------------------:|
| user:manage | yes | no | no | no |
| struktura manage | yes | no | no | no |
| course:create | yes | yes* | no | no |
| course:update (own) | yes | yes | limited | no |
| content:manage | yes | yes | limited | no |
| content:view | yes | yes | yes | yes |
| assignment:manage | yes | yes | no | no |
| assignment:submit | no | no | no | yes |
| assignment:grade | yes | yes | yes | no |
| quiz:manage | yes | yes | no | no |
| quiz:attempt | no | no | no | yes |
| gradebook:view_course | yes | yes | yes | no |
| gradebook:view_own | yes | yes | yes | yes |
| gradebook:edit | yes | yes | limited | no |

\* Instructor kurs yaratishi institution policy ga bog‘liq; default: admin yaratadi yoki instructor ga ruxsat beriladi — spec da aniqlanadi.

## Qoidalar

1. Tekshiruv **faqat UI da emas** — API/server.  
2. TA hech qachon kurs sozlamalarini o‘chira olmaydi (default).  
3. Student boshqa talaba bahosini ko‘ra olmaydi.  
4. Dean/dept_head default **read-mostly**; yozish alohida ADR.

## Audit

P1: `gradebook:edit`, `user:manage`, rol o‘zgarishi — audit log.
