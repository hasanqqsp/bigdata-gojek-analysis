# IMPLEMENTATION PLAN

## Gojek Review Analytics Big Data Project

Project ini bertujuan membangun pipeline analitik review aplikasi Gojek berbasis Big Data dan NLP untuk:

- sentiment analysis
- topic modeling
- trend analysis
- dashboard analytics

Pendekatan implementasi:
MVP First → Scale Later

---

# 1. PROJECT OBJECTIVES

## Tujuan Utama

Membangun sistem yang dapat:

1. Mengambil review aplikasi Gojek dari Google Play Store
2. Membersihkan dan memproses data review
3. Melakukan sentiment analysis Bahasa Indonesia
4. Menampilkan insight dalam dashboard interaktif

---

# 2. IMPLEMENTATION STRATEGY

## Phase 1 — MVP (WAJIB)

Fokus:

- scraper berjalan
- pipeline data berjalan
- sentiment analysis berhasil
- dashboard tersedia

## Phase 2 — Scaling

Fokus:

- optimasi big data
- distributed processing
- automation
- streaming pipeline

---

# 3. TECH STACK

## Initial Stack (MVP)

| Component     | Technology              |
| ------------- | ----------------------- |
| Language      | Python 3.11             |
| Scraper       | google-play-scraper     |
| Processing    | Pandas                  |
| Storage       | CSV + Parquet           |
| NLP           | Transformers + IndoBERT |
| Visualization | PowerBI / Looker Studio |
| Environment   | Virtual Environment     |

---

# 4. PROJECT STRUCTURE

```text
gojek-review-analytics/
│
├── data/
│   ├── raw/
│   ├── clean/
│   └── curated/
│
├── notebooks/
├── scripts/
├── models/
├── dashboard/
│
├── requirements.txt
└── README.md
```
