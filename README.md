# log-analyzer

Script Python untuk menghitung jumlah baris tiap level (ERROR, WARNING, INFO, CRITICAL, DEBUG) di sebuah file log, dengan opsi menyimpan hasil ke JSON.

## Cara pakai

```
python3 log_analyzer.py <file-log>
python3 log_analyzer.py <file-log> --json hasil.json
python3 log_analyzer.py -h
```

## Contoh output

```
$ python3 log_analyzer.py sample.log
ERROR: 3
WARNING: 2
INFO: 3
CRITICAL: 0
DEBUG: 0
```

## Catatan

- `sample.log` berisi data dummy, bukan log production.
- Level dicocokkan sebagai teks huruf besar persis. Baris yang memuat dua nama level dihitung di keduanya.
- Exit code: 0 = sukses, 1 = file tidak ditemukan atau tidak bisa dibaca.
