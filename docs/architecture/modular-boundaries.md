# Modular boundaries (bounded contexts)

Har bir modul o‘z domenining egasi. Boshqa modulga faqat published API / application service orqali murojaat.

## Modullar

| Modul | Mas’uliyat | Asosiy entitylar |
|-------|------------|------------------|
| **Identity** | User, auth, sessiya, parol | User, Session |
| **AccessControl** | Rollar, ruxsat tekshiruvi | Role, Permission, CourseStaff |
| **AcademicStructure** | Fakultet, kafedra, guruh, term | Faculty, Department, StudentGroup, Term |
| **Courses** | Kurs, enrollment, modul/dars skeleti | Course, Enrollment, CourseModule, Lesson |
| **Content** | Dars kontenti, fayl bog‘lanishi | ContentBlock, FileAsset ref |
| **Assessment** | Assignment, Quiz, urinishlar | Assignment, Submission, Quiz, Attempt |
| **Gradebook** | Baholar agregatsiyasi / posting | GradeEntry |
| **Progress** | Lesson progress | LessonProgress |
| **Notifications** | In-app / email eventlari | Notification |
| **Files** | Yuklash, storage key, virus scan hook (keyin) | FileAsset |
| **Admin** | Operatsion UI use-cases (orchestration) | — |
| **Integrations.Hemis** | Ixtiyoriy sync (keyinroq) | Mapping tables |

## Bog‘liqlik qoidalari

```text
Identity ← AccessControl
AcademicStructure ← Courses
Courses ← Content, Assessment, Progress
Assessment → Gradebook
Courses / Assessment / Gradebook → Notifications
* → Files (asset ids)
Integrations.Hemis → Identity, AcademicStructure, Courses (faqat adapter ichida)
```

**Taqiqlanadi:**

- Core modulning `Integrations.Hemis` ni import qilishi  
- UI ning to‘g‘ridan-to‘g‘ri DB ga ulanishi  
- Gradebook ning Content tafsilotlariga chuqur bog‘lanishi (faqat score eventlari)  

## Package / papka mapping (kod kelganda)

Taklif (stack lock dan keyin tasdiqlanadi):

```text
apps/web
apps/api
packages/ or src/modules/
  identity/
  access-control/
  academic-structure/
  courses/
  content/
  assessment/
  gradebook/
  progress/
  notifications/
  files/
  admin/
integrations/hemis/   # ixtiyoriy, alohida
```

## Anti-corruption

HEMIS DTO → ichki `User` / `StudentGroup` mapper faqat adapter da. Core hech qachon HEMIS JSON strukturasiga bog‘lanmaydi.
