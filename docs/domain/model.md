# Domen modeli (entitylar)

> Konseptual model — DB schema emas. Stack lock dan keyin physical schema ADR/migration da.

## Diagramma (konsept)

```mermaid
erDiagram
  User ||--o{ Membership : has
  Role ||--o{ Membership : grants
  Faculty ||--o{ Department : contains
  Faculty ||--o{ StudentGroup : has
  Term ||--o{ Course : offers
  Course ||--o{ CourseModule : contains
  CourseModule ||--o{ Lesson : contains
  Course ||--o{ Enrollment : has
  User ||--o{ Enrollment : enrolls
  Course ||--o{ Assignment : has
  Course ||--o{ Quiz : has
  Assignment ||--o{ Submission : receives
  Quiz ||--o{ QuizAttempt : has
  Course ||--o{ GradeEntry : grades
  Lesson ||--o{ LessonProgress : tracks
  Course ||--o{ Notification : emits
```

## Asosiy entitylar

### User
- id, email, passwordHash, fullName, locale, status  
- `externalIds` (json, ixtiyoriy: hemisId va hokazo) — majburiy emas  

### Role
- code: `admin | instructor | ta | student | dean | dept_head`  
- Tizim rollari; kursga xos rollar Membership / CourseStaff orqali  

### Membership / CourseStaff
- User + Course + roleInCourse (`instructor | ta`)  
- Institutsional rol UserRole orqali (Admin, Dean, …)  

### Faculty / Department
- nom, kod, aktiv  

### StudentGroup
- nom, kod, facultyId, departmentId?, studyMode, termId?  

### Term
- nom, startsAt, endsAt, status  

### Course
- title, code, termId, facultyId?, status (`draft | published | archived`)  
- description  

### Enrollment
- userId, courseId, groupId?, status (`active | completed | dropped`)  
- enrolledAt  

### CourseModule / Lesson
- title, position, published  
- Lesson: content blocks (matn, fayl ref, link)  

### FileAsset
- storageKey, filename, mime, size, uploadedBy  

### Assignment
- courseId, title, dueAt, maxScore  
- Submission: userId, submittedAt, files, text, score?, feedback?, gradedBy?  

### Quiz / Question / QuizAttempt
- Quiz: courseId, settings  
- Question: type, stem, options, answer key  
- Attempt: userId, startedAt, submittedAt, score  

### GradeEntry
- courseId, userId, source (`assignment | quiz | manual`), sourceId?, score, maxScore, posted  

### LessonProgress
- lessonId, userId, status (`not_started | in_progress | completed`), updatedAt  

### Notification
- userId, type, payload, readAt, createdAt  

## Invariantlar

1. Enrollment bo‘lmasa talaba kurs kontentiga kira olmaydi (publish qoidalari bilan).  
2. Baho yozuvi CourseStaff yoki Admin ruxsati bilan.  
3. Term `closed` bo‘lsa yangi enrollment default taqiqlanadi (policy).  
4. HEMIS maydonlari ixtiyoriy; null bo‘lsa tizim to‘liq ishlaydi.  

## Keyingi aniqlashtirishlar (spec bosqichi)

- Bir kursga ko‘p guruh  
- Weighted grade categories  
- Late submission policy  
- Soft-delete vs archive  
