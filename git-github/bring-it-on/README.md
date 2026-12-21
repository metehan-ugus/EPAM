# Bring It On

> `master` yerine bu repodaki `main` dalı kullanıldı.

## Görev

This task is performed immediately after the previous one (I Can Win).

1. Add a .gitignore file to the project and configure it to hide files with the extension **.db, .log** and directories with the names **target** or **bin**.
2. Create a feature branch and add two commits to it.
3. Merge the feature branch in master.
4. Return to feature and create the arrows.txt file with the following contents:
   ```
   The ship glides gently on the waves
   As day turns into night
   ```
   Make a commit.
5. Go to master. Create the arrows.txt file there and add the following text:
   ```
   One thousand burning arrows
   Fill the starlit sky
   ```
   Make a commit.
6. Merge feature in master resolving the conflict: save all 4 lines in arrows.txt file in the order they were added in steps 4 and 5.

## İlerleme

- [x] 1. [`.gitignore`](.gitignore) — bu klasöre özel; kurallar sadece burada geçerli (`9c1bb13`)
- [x] 2. `feature` dalı, iki commit (`847e361`, `196f75a`)
- [x] 3. `main`'e merge (fast-forward)
- [x] 4. `feature`'da `arrows.txt` (`bceb352`)
- [x] 5. `main`'de `arrows.txt` (`85b492c`)
- [x] 6. Çakışmalı merge, 4 satır doğru sırada (`9ce520d`)

## Kullanılan komutlar / notlar

**1. .gitignore**

```
Set-Content .gitignore "*.db", "*.log", "target/", "bin/"
git check-ignore -v test.db app.log target/x.txt bin/y.txt   # hangi kural eşleşti?
git status --short --ignored                                 # yok sayılanlar "!!" ile
```

**2–3. Dal ve merge**

```
git switch -c feature          # dal oluştur + geç
git commit -am "..."           # -a: takip edilen dosyalardaki değişiklikleri de ekler
git switch main
git merge feature              # main'de yeni commit yoksa: Fast-forward
```

**4–6. Çakışma**

```
git merge feature              # CONFLICT (add/add): Merge conflict in arrows.txt
```

Dosyada `<<<<<<< HEAD` … `=======` (main) ve `=======` … `>>>>>>> feature` (feature) blokları oluşur.
İşaretleri silip satırları istenen sıraya koy, sonra:

```
git add arrows.txt             # çakışma çözüldü
git commit --no-edit           # varsayılan "Merge branch 'feature'" mesajı
```

**Ders:** Windows PowerShell 5.1'de `echo "..." > dosya` UTF-16 yazar; Git dosyayı binary sanar
(`Bin 0 -> 46 bytes`) ve binary dosyalarda çakışma işaretleri oluşturamaz. Metin dosyası için
`Set-Content` / `Add-Content` kullan (`feature-one.txt` / `feature-two.txt` bu yüzden UTF-16 kaldı).
