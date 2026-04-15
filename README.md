# 🚀 DBT Transformation Pipeline — Portofolio Data Engineering

> End-to-end data transformation pipeline menggunakan **Python**, **PostgreSQL**, dan **dbt** dengan arsitektur berlapis (staging → intermediate → mart) dan validasi data otomatis.

---

## 📌 Deskripsi Project

Pipeline ini mengambil data e-commerce mentah dari dataset publik **Olist Brazilian E-commerce**, memuatnya ke PostgreSQL, lalu mentransformasikannya menjadi data mart yang siap dianalisis menggunakan dbt — dengan pendekatan **modular code** dan **clean code** di setiap lapisan.

---

## 🏗️ Arsitektur Pipeline

```
CSV Dataset (Olist)
       │
       ▼
  Python Loader          ← Membaca CSV, load ke PostgreSQL raw schema
       │
       ▼
PostgreSQL (raw schema)  ← Data mentah tersimpan
       │
       ▼
  dbt Staging            ← Rename kolom, cast tipe data, filter null
       │
       ▼
  dbt Intermediate       ← JOIN antar tabel, kalkulasi logika bisnis
       │
       ▼
  dbt Mart               ← Tabel final siap dikonsumsi dashboard/analyst
       │
       ▼
PostgreSQL (transformed) ← Hasil transformasi tersimpan
```

---

## 🛠️ Tech Stack

| Tools | Kegunaan |
|---|---|
| **Python 3.11** | Script loader CSV ke PostgreSQL |
| **PostgreSQL** | Database penyimpanan raw & transformed data |
| **dbt-postgres 1.7** | Transformasi data berlapis & dokumentasi |
| **SQLAlchemy** | Koneksi Python ke PostgreSQL |
| **Pandas** | Membaca dan memuat file CSV |
| **python-dotenv** | Manajemen environment variable |

---

## 📂 Struktur Project

```
dbt-pipeline-portofolio/
│
├── data/                                  # Raw dataset CSV
│   ├── olist_orders_dataset.csv
│   ├── olist_customers_dataset.csv
│   └── olist_order_items_dataset.csv
│
├── load_data/                             # Python loader (modular)
│   ├── __init__.py
│   ├── config.py                          # Konfigurasi koneksi DB
│   ├── loader.py                          # Logic load CSV → PostgreSQL
│   └── main.py                            # Entry point
│
├── dbt_project/                           # dbt project
│   ├── dbt_project.yml                    # Konfigurasi project dbt
│   └── models/
│       ├── sources.yml                    # Deklarasi sumber data
│       ├── staging/                       # Layer 1: cleaning ringan
│       │   ├── stg_orders.sql
│       │   ├── stg_customers.sql
│       │   └── schema.yml
│       ├── intermediate/                  # Layer 2: logika bisnis
│       │   ├── int_orders_enriched.sql
│       │   └── schema.yml
│       └── marts/                         # Layer 3: tabel final
│           ├── mart_order_summary.sql
│           └── schema.yml
│
├── .env.example                           # Template environment variable
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup & Cara Menjalankan

### 1. Clone Repository

```bash
git clone https://github.com/username/dbt-pipeline-portofolio.git
cd dbt-pipeline-portofolio
```

### 2. Buat Conda Environment

```bash
conda create -n dbt-pipeline python=3.11 -y
conda activate dbt-pipeline
pip install -r requirements.txt
```

### 3. Setup PostgreSQL

```sql
-- Buat database baru
CREATE DATABASE olist_db;
```

### 4. Konfigurasi Environment Variable

```bash
cp .env.example .env
# Buka .env dan isi password PostgreSQL kamu
```

### 5. Konfigurasi dbt Profile

Buat file `~/.dbt/profiles.yml`:

```yaml
dbt_project:
  target: dev
  outputs:
    dev:
      type: postgres
      host: localhost
      port: 5432
      user: postgres
      password: your_password
      dbname: olist_db
      schema: transformed
      threads: 1
```

### 6. Download Dataset

Download dari [Kaggle — Olist Brazilian E-commerce](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) dan taruh 3 file ini di folder `data/`:
- `olist_orders_dataset.csv`
- `olist_customers_dataset.csv`
- `olist_order_items_dataset.csv`

### 7. Jalankan Pipeline

```bash
# Load CSV ke PostgreSQL
cd load_data
python main.py

# Masuk ke folder dbt
cd ../dbt_project

# Test koneksi
dbt debug

# Jalankan transformasi
dbt run

# Jalankan validasi data
dbt test

# Generate dokumentasi
dbt docs generate
dbt docs serve
```

---

## 🧱 Konsep dbt: Layered Architecture

### Staging Layer
- Satu model = satu tabel sumber
- Hanya rename kolom, cast tipe data, filter null
- Tidak ada JOIN atau agregasi

### Intermediate Layer
- JOIN antar staging model
- Kalkulasi logika bisnis (durasi pengiriman, flag tepat waktu)
- Tidak dikonsumsi langsung oleh dashboard

### Mart Layer
- Agregasi final per kota dan provinsi
- Siap dikonsumsi oleh dashboard atau analyst
- Disimpan sebagai tabel fisik (bukan view)

---

## ✅ Hasil dbt Test

```
PASS=10  WARN=0  ERROR=0  SKIP=0  TOTAL=11
```

| Test | Model | Status |
|---|---|---|
| not_null + unique | stg_orders.order_id | ✅ PASS |
| not_null + unique | stg_customers.customer_id | ✅ PASS |
| accepted_values | stg_orders.order_status | ✅ PASS |
| not_null | stg_orders.purchased_at | ✅ PASS |
| not_null + unique | int_orders_enriched.order_id | ✅ PASS |
| not_null | mart_order_summary.customer_state | ✅ PASS |
| not_null | mart_order_summary.total_orders | ✅ PASS |

---

## 🧠 Konsep Clean Code yang Diterapkan

| Prinsip | Implementasi |
|---|---|
| **Single Responsibility** | `config.py` hanya config, `loader.py` hanya load data |
| **Separation of Concerns** | Python untuk load, dbt untuk transform |
| **Layered Architecture** | staging → intermediate → mart |
| **Idempotency** | `if_exists="replace"` — aman dijalankan berulang |
| **Data Lineage** | `{{ ref() }}` membangun dependency graph otomatis |
| **Self-documenting** | `schema.yml` sekaligus dokumentasi dan test |
| **Environment Config** | Credentials dari `.env`, tidak di-hardcode |

---

## 📊 Output Mart

Tabel `transformed.mart_order_summary` berisi:

| Kolom | Deskripsi |
|---|---|
| `customer_state` | Provinsi customer |
| `customer_city` | Kota customer |
| `total_orders` | Total order yang delivered |
| `avg_delivery_days` | Rata-rata hari pengiriman |
| `on_time_deliveries` | Jumlah pengiriman tepat waktu |
| `on_time_rate_pct` | Persentase tepat waktu (%) |

---

## 📖 Dataset

**Olist Brazilian E-Commerce Public Dataset**
- Sumber: [Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
- Lisensi: CC BY-NC-SA 4.0
- Deskripsi: Data transaksi e-commerce Brasil dari 2016–2018 (~100k orders)

---

## 👤 Author

**Nama Kamu**
- GitHub: [@rifkyalfitroh58-droid](https://github.com/rifkyalfitroh58-droid)
- LinkedIn: [linkedin.com/in/Rifky Alfitroh](https://linkedin.com/in/Rifky Alfitroh)
