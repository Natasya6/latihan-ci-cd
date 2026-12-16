

\# Automasi CI/CD - Code Quality



Repository ini dibuat untuk praktikum automasi CI/CD menggunakan Python, GitHub Actions, Ruff, Black, dan Pytest.



\## 1. Teknologi yang Digunakan



\- Python 3.11

\- Ruff untuk pemeriksaan kualitas kode (linting).

\- Black untuk pemeriksaan format kode.

\- Pytest untuk pengujian program.

\- Pytest-cov untuk mengukur code coverage.

\- Pre-commit untuk menjalankan pemeriksaan sebelum commit.

\- GitHub Actions untuk menjalankan CI secara otomatis.



\## 2. Menjalankan Pemeriksaan Secara Lokal



Aktifkan virtual environment, kemudian jalankan:



\### Pemeriksaan Ruff



```bash

ruff check .

```



\### Pemeriksaan Black



```bash

black --check .

```



\### Menjalankan Pengujian dan Coverage



```bash

pytest -v --cov=. --cov-fail-under=80

```



\## 3. Pipeline CI/CD



GitHub Actions menjalankan pemeriksaan secara otomatis ketika terjadi:



\- Push ke branch main.

\- Pull Request menuju branch main.



Tahapan pipeline:



1\. Checkout repository.

2\. Setup Python.

3\. Install dependencies.

4\. Lint menggunakan Ruff.

5\. Format check menggunakan Black.

6\. Menjalankan pengujian menggunakan Pytest.

7\. Memeriksa code coverage minimal 80%.



\## 4. Hasil Pengujian



Berdasarkan hasil pengujian GitHub Actions:



\- Total pengujian: 2.

\- Pengujian berhasil: 2.

\- Pengujian gagal: 0.

\- Total coverage: 100%.

\- Batas minimal coverage: 80%.



\## 5. Branch Protection dan Pull Request



Repository menggunakan Branch Protection pada branch main dengan status check `quality`.



Pengujian Pull Request dilakukan dengan dua kondisi:



\- CI gagal ketika terdapat pengujian yang salah.

\- CI berhasil setelah pengujian diperbaiki.



\## 6. Kesimpulan



Praktikum ini berhasil menerapkan automasi pemeriksaan kualitas kode dan pengujian menggunakan GitHub Actions. Pipeline dapat mendeteksi kesalahan pengujian dan memastikan code coverage memenuhi batas minimal 80%.



