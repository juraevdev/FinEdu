# Arxitektura overview (C4 L1–L2)

## L1 — System context

```mermaid
flowchart LR
  Student[Talaba]
  Instructor[Oqituvchi]
  Admin[Admin]
  JizPiLMS[JizPi_LMS]
  Email[Email_Provider]
  Storage[File_Storage]
  Hemis[HEMIS_Optional]

  Student --> JizPiLMS
  Instructor --> JizPiLMS
  Admin --> JizPiLMS
  JizPiLMS --> Email
  JizPiLMS --> Storage
  Hemis -.->|keyinroq_adapter| JizPiLMS
```

- Asosiy actorlar LMS bilan to‘g‘ridan-to‘g‘ri ishlaydi.  
- HEMIS majburiy emas.  

## L2 — Containers (mantiqiy)

```mermaid
flowchart TB
  WebApp[Web_App_SPA_or_SSR]
  Api[API_Application]
  Workers[Background_Workers]
  Db[(Primary_Database)]
  Files[(Object_File_Store)]
  Cache[(Cache_Optional)]
  HemisAdapter[HEMIS_Adapter_Later]

  WebApp --> Api
  Api --> Db
  Api --> Files
  Api --> Cache
  Workers --> Db
  Workers --> EmailSvc[Email]
  HemisAdapter -.-> Api
  HemisAdapter -.-> Db
```

### Web App
- Talaba / o‘qituvchi / admin UI  
- Responsive; modern UI standarti  

### API Application
- Auth, RBAC, business use-cases  
- Stateless (miqyos uchun)  

### Background Workers
- Email, og‘ir import, keyinroq sync joblar  

### Primary Database
- Relatsion model afzal (akademik ma’lumot)  

### Object / File Store
- Materiallar, topshiriq fayllari  

### HEMIS Adapter (keyinroq)
- Alohida modul/package; core use-case lar import qilmaydi  

## Deploy (konsept, lock emas)

- Single institution deploy (on-prem yoki cloud)  
- HTTPS terminator / reverse proxy  
- Backup DB + files  

## Bog‘liq

- Modullar: [modular-boundaries.md](modular-boundaries.md)  
- Oqimlar: [data-flow.md](data-flow.md)  
