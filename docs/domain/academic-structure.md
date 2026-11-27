# Akademik struktura

## Ierarxiya

```text
Institut (JizPI)
 └── Fakultet
      └── Kafedra
           └── (Fan / Course template ixtiyoriy)
      └── Guruh (talabalar guruhi)
           └── Enrollment → Course instance (semestrda)
```

## JizPI fakultetlar (joriy manba: jizpi.uz)

1. Transport muhandisligi (Transportation Engineering)  
2. Sanoat texnologiyalari (Industrial technologies)  
3. Qurilish muhandisligi (Civil engineering)  
4. Energetika (Power Engineering)  
5. Kibersport (Esports)  

> Eski manbalarda 7 fakultet uchrashi mumkin — LMS seed data uchun **joriy rasmiy ro‘yxat** asos. O‘zgarish bo‘lsa admin UI orqali tahrirlanadi.

## Ta’lim shakllari

- Kunduzgi  
- Kechki  
- Sirtqi  
- Masofaviy  

`StudyMode` enum sifatida Guruh yoki Enrollment da saqlanadi (aniq joy model.md da).

## Semestr (Term)

- Nom, boshlanish/tugash sanasi, holat: `planned | active | closed`
- Kurs instance odatda bitta Term ga bog‘lanadi

## Guruh

- Kod/nom (masalan yo‘nalish+yil)
- Fakultet (va ixtiyoriy kafedra)
- StudyMode
- A’zolar: talabalar
- Kurator / advisor ixtiyoriy (User bog‘lanishi)

## Kurs instance

LMS dagi asosiy o‘quv birligi:

- Nom / kod  
- Term  
- Bir yoki bir necha guruh (yoki to‘g‘ridan-to‘g‘ri enrollment)  
- Instructor(lar) va TA(lar)  
- Modullar → darslar → kontent/assessment  

Aniq cardinality: [model.md](model.md).
