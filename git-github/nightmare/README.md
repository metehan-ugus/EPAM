# Nightmare!

Önceki 4 görev baştan, sadece Git Bash'te (`echo`, `cat`, `vi`; tarayıcı yalnızca GitHub için).

- Görev reposu: [`metehan-ugus/epam-git-nightmare`](https://github.com/metehan-ugus/epam-git-nightmare) — yerelde `repo/` klasörüne klonlandı (EPAM reposu `.gitignore` ile yok sayar)
- Hardcore kopyası: [`metehan-ugus/epam-git-nightmare-copy`](https://github.com/metehan-ugus/epam-git-nightmare-copy)

## Görev

To complete this task, you will need to repeat all 4 previous ones using only the MINGW64 command line (in which git works).
You cannot use file managers, GUI text editors, gitk / git gui. You are allowed to use the browser only for github operations.
Everything else is only through the console. This is the most difficult task in this course.

Commands that may be useful to you: `echo`, `cd`, `cat`, `vi`

## İlerleme

- [x] I Can Win — repo açıldı + klonlandı, `song.txt` (`b98bd94`), web'den "finish my song" (`32a6a56`), `git pull`
- [x] Bring It On — `.gitignore`, `feature` + 2 commit, fast-forward merge, `arrows.txt` çakışması `vi` ile çözüldü (`b1292cb`)
- [x] Hurt Me Plenty — `storm` + 2 commit, `pursuit.txt` + `session1` (`6e051c3`), rebase (`7979acb`)
- [x] Hardcore — her şey push, `epam-git-nightmare-copy`'ye push, `ls-remote` çıktıları aynı, remote geri alındı

## Kullanılan komutlar / notlar

**Git Bash temelleri**

```bash
cd /d/projects/EPAM          # D:\ → /d/
pwd                          # neredeyim
ls                           # dosyalar
echo "satır" > dosya         # oluştur / üzerine yaz
echo "satır" >> dosya        # sona ekle
cat dosya                    # içeriği göster
touch dosya                  # boş dosya
mkdir klasor
clear                        # ekranı temizle (vi sonrası bozulursa)
```

- Git for Windows 2.56'da pencere başlığı `MINGW64` değil `UCRT64`; aynı Git Bash.
- Git Bash'teki `echo` düz metin yazar (PowerShell 5.1'deki `>` gibi UTF-16 değil).

**Boş repoyu klonlayıp ilk push**

```bash
git clone git@github.com:metehan-ugus/epam-git-nightmare.git repo   # "cloned an empty repository" normal
git push -u origin main      # -u: yerel main'i origin/main'e bağlar; sonra sadece git push / pull
```

**vi ile çakışma çözümü**

| Tuş | İş |
|---|---|
| `:set number` | satır numaraları |
| `7G` / `1G` / `G` | 7. satıra / ilk satıra / son satıra git |
| `dd` / `2dd` | satırı / 2 satırı sil (kes) |
| `p` | kesileni alta yapıştır |
| `u` | geri al |
| `Esc` | komut moduna dön |
| `:wq` | kaydet + çık |
| `:q!` | kaydetmeden çık |

İşaret satırlarını aşağıdan yukarı silmek satır numaralarının kaymasını önler.
`git commit` (mesajsız) merge mesajını vi'de açar; `:wq` ile onaylanır. vi kapandıktan sonra bash'e
yazılan `:wq` sadece "command not found" verir, zararsız.

**Hardcore**

```bash
git push origin --all && git push origin --tags
git remote set-url origin git@github.com:metehan-ugus/epam-git-nightmare-copy.git
git push origin --all && git push origin --tags
git ls-remote --heads --tags <repo-1>     # iki çıktı birebir aynı olmalı
git ls-remote --heads --tags <repo-2>
git remote set-url origin git@github.com:metehan-ugus/epam-git-nightmare.git
git fetch
```
