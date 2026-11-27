# Asosiy ma’lumot oqimlari

## 1. Login

```mermaid
sequenceDiagram
  participant U as User
  participant W as WebApp
  participant A as API
  participant I as Identity
  participant AC as AccessControl

  U->>W: credentials
  W->>A: login
  A->>I: authenticate
  I-->>A: user
  A->>AC: loadRoles
  A-->>W: session_or_token
```

## 2. Kurs kontentini ko‘rish (talaba)

1. Auth + `course:view` + active Enrollment tekshiruvi  
2. Courses → published modules/lessons  
3. Content → blocks + File signed URLs  
4. Progress → last state  

## 3. Topshiriq topshirish

```mermaid
sequenceDiagram
  participant S as Student
  participant API as API
  participant F as Files
  participant AS as Assessment
  participant N as Notifications

  S->>API: upload_file
  API->>F: store
  F-->>API: fileId
  S->>API: submit_assignment
  API->>AS: create_submission
  AS->>N: emit_submitted
  N-->>S: optional_ack
```

## 4. Baholash

1. Instructor/TA: `assignment:grade`  
2. Assessment submission score + feedback  
3. Gradebook GradeEntry upsert  
4. Notification → student  

## 5. Admin: guruh va enrollment

1. AcademicStructure da guruh yaratish  
2. Users ni guruhga qo‘shish  
3. Course + enrollments bulk/manual  
4. Instructors CourseStaff ga biriktiriladi  

## 6. HEMIS sync (keyinroq, ixtiyoriy)

1. Adapter credentials / job trigger  
2. Tashqi DTO olish  
3. Map → ichki User / Group (externalIds to‘ldirish)  
4. Core API yoki application services chaqirish  
5. Core hech qachon adapterga callback qilmaydi  

Failure: sync job xatosi yadro login/kurs oqimini to‘xtatmaydi.
