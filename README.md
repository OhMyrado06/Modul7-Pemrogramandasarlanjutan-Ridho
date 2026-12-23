# Modul 7: Inheritance dan Overriding

Kumpulan contoh dan latihan Python untuk mempelajari konsep pemrograman berorientasi objek (OOP), khususnya pewarisan kelas (*inheritance*), penggantian metode (*method overriding*), dan penggunaan `super()`.

Materi ditujukan untuk pemula. Setiap file merupakan contoh mandiri yang bisa dijalankan satu per satu.

## Tujuan pembelajaran

Setelah mencoba file-file di folder ini, Anda diharapkan dapat:

- memahami hubungan antara kelas (*class*) dan objek (*object*);
- membuat atribut dan metode pada kelas;
- menggunakan `__init__` untuk menginisialisasi objek;
- membuat subclass yang mewarisi perilaku superclass;
- menambahkan atau mengganti perilaku metode pada subclass;
- menggunakan `super()` untuk menggunakan kembali kode superclass;
- memahami pewarisan satu tingkat dan pewarisan bertingkat;
- melihat polimorfisme sederhana melalui metode yang perilakunya berbeda sesuai jenis objek;
- memahami mengapa definisi metode dengan nama sama tidak berfungsi seperti *overloading* tradisional di Python.

## Persiapan

Pastikan Python sudah terpasang. Contoh-contoh dalam folder ini hanya memakai fitur bawaan Python; tidak memerlukan instalasi paket tambahan.

Buka terminal di folder ini, lalu jalankan file, misalnya:

```powershell
python .\KonsepInheritance.py
```

Jalankan setiap file secara terpisah. File-file ini adalah contoh pembelajaran mandiri, bukan satu aplikasi yang harus dijalankan sekaligus.

## Daftar file

| File | Materi |
|---|---|
| [KonsepInheritance.py](./KonsepInheritance.py) | Contoh dasar pewarisan: `Dog` menggunakan metode dari `Animal`. |
| [SingleInheritance.py](./SingleInheritance.py) | Pewarisan satu tingkat: `Bird` mewarisi `Animal` dan menambahkan metode `fly()`. |
| [PewarisanBertingkat.py](./PewarisanBertingkat.py) | Pewarisan bertingkat: `Penguin` mewarisi perilaku melalui `Bird` dari `Animal`. |
| [KonsepOverriding.py](./KonsepOverriding.py) | Subclass mengganti metode `sound()` milik superclass. |
| [LatihanOverriding.py](./LatihanOverriding.py) | Subclass `Student` dan `Teacher` memberikan perilaku `greet()` yang berbeda. |
| [LatihanInheritance.py](./LatihanInheritance.py) | Pewarisan atribut dan metode dengan `Person`, `Student`, dan `Teacher`. |
| [SubclassdariSuperclass.py](./SubclassdariSuperclass.py) | Subclass `Car` memperluas `Vehicle` dengan atribut jumlah pintu. |
| [MetodeSuper().py](./MetodeSuper().py) | Memanggil konstruktor dan metode parent menggunakan `super()`. |
| [OverridingMetode.py](./OverridingMetode.py) | Memanggil metode parent dari metode yang di-override. |
| [TokoOnlineInheritance.py](./TokoOnlineInheritance.py) | Studi kasus produk elektronik dan pakaian yang mewarisi `Product`. |
| [TugasInheritance.py](./TugasInheritance.py) | Studi kasus produk buku dan laptop dengan atribut khusus masing-masing. |
| [StudiKasusOverriding.py](./StudiKasusOverriding.py) | Jenis rekening menyediakan suku bunga yang berbeda. |
| [TugasBankAccountOverriding.py](./TugasBankAccountOverriding.py) | Menggunakan overriding dan polimorfisme untuk menghitung bunga rekening. |
| [OverloadingTidakDidukungPython.py](./OverloadingTidakDidukungPython.py) | Menjelaskan definisi metode bernama sama dan penggunaan parameter default. |

## Konsep penting

### Class, object, atribut, dan metode

Kelas adalah cetak biru untuk membuat objek. Atribut menyimpan data objek, sedangkan metode adalah fungsi yang dimiliki kelas. Sebagai contoh, `Person` dapat menjadi kelas; objek orang memiliki atribut seperti `name` dan `age`, serta metode seperti `introduce()`.

Parameter `self` merujuk pada objek yang sedang menjalankan metode. Atribut seperti `self.name` adalah data yang disimpan pada objek tersebut.

### Inheritance

Pewarisan memungkinkan kelas baru menggunakan atribut atau metode kelas yang lebih umum. Contohnya, `Student` dan `Teacher` adalah jenis `Person`, sedangkan `Car` adalah jenis `Vehicle`.

Kelas asal disebut superclass atau parent class. Kelas yang mewarisi disebut subclass atau child class. Subclass juga dapat menambahkan atribut dan metode miliknya sendiri.

### `__init__` dan `super()`

Metode `__init__` dijalankan saat objek dibuat dan biasanya digunakan untuk menyiapkan atribut. Jika subclass memiliki `__init__` sendiri, `super().__init__(...)` dapat memanggil konstruktor superclass agar atribut umum tetap diinisialisasi.

`super()` juga dapat digunakan di metode lain. Contohnya, metode subclass dapat memanggil metode superclass terlebih dahulu, lalu melakukan pekerjaan tambahan.

### Overriding dan polimorfisme

Overriding terjadi ketika subclass mendefinisikan metode dengan nama yang sama dengan metode superclass. Pemanggilan metode pada objek subclass akan menggunakan perilaku subclass tersebut.

Polimorfisme terlihat ketika kode yang sama bekerja dengan beberapa jenis objek, tetapi hasilnya mengikuti jenis objek yang diberikan. Pada contoh rekening, pemanggilan `account.get_interest_rate()` menghasilkan suku bunga sesuai jenis rekeningnya.

### Overloading di Python

Dalam beberapa bahasa pemrograman, *overloading* berarti mendefinisikan beberapa metode bernama sama dengan parameter berbeda. Pada contoh di folder ini, definisi `add()` yang kedua menggantikan definisi `add()` pertama. Salah satu solusi sederhana adalah menggunakan parameter default, misalnya `c=0`, seperti pada `add_fleksibel()`.

## Urutan belajar yang disarankan

1. Mulai dari `KonsepInheritance.py`, lalu lanjut ke `SingleInheritance.py`.
2. Pelajari konstruktor dan `super()` melalui `LatihanInheritance.py` dan `MetodeSuper().py`.
3. Bandingkan contoh overriding di `KonsepOverriding.py` dan `LatihanOverriding.py`.
4. Coba pewarisan bertingkat di `PewarisanBertingkat.py`.
5. Pelajari studi kasus produk dan rekening.
6. Akhiri dengan `OverloadingTidakDidukungPython.py`.

Saat belajar, ubah satu nilai atau satu pemanggilan metode, jalankan kembali file-nya, lalu amati perubahan output. Dengan begitu, Anda dapat melihat langsung bagaimana objek dan metode bekerja.
