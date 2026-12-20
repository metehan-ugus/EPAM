# I Can Win

> Bu görev için ayrı bir repo açılmadı; `metehan-ugus/EPAM` reposu (bu repo) kullanıldı.
> Adım 3'ün amacı (GitHub'da repo açıp yerele klonlamak) bu repoyla zaten karşılanıyor.

## Görev

1. Install git and generate a pair of ssh keys. Authorize the public key on github.com.
2. Specify your user.name and user.email in git.
3. Create a new repository on github.com and clone it locally to your computer.
4. Create a file called song.txt and put there half the text of your favorite song.
5. Make a commit called "add first half of my favorite song" and send it to the server.
6. Make sure github has a song.txt file with the lyrics.
7. Using the github's web interface, add the second half of the lyrics and make a commit with the name "finish my song".
8. Make a pull in the local repository and make sure that the commit you created on github is pulled up and you have all the lyrics.

## İlerleme

- [x] 1. SSH anahtarı (`ed25519`) GitHub'da kayıtlı, remote SSH'a çevrildi
- [x] 2. `user.name` / `user.email` ayarlı
- [x] 3. Repo (bu repo, `metehan-ugus/EPAM`)
- [x] 4. [`song.txt`](song.txt) (ilk yarı)
- [x] 5. Commit "add first half of my favorite song" + push (`c15adc6`)
- [x] 6. GitHub'da kontrol
- [x] 7. Web arayüzünden ikinci yarı, commit "finish my song" (`c860200`)
- [x] 8. `git pull` ve kontrol

## Kullanılan komutlar / notlar

**1. SSH**

```
ssh-keygen -t ed25519                                        # anahtar çifti (~/.ssh/id_ed25519 + .pub)
Get-Content $env:USERPROFILE\.ssh\id_ed25519.pub | Set-Clipboard
# GitHub → Settings → SSH and GPG keys → New SSH key → yapıştır
ssh -T git@github.com                                        # "Hi metehan-ugus! You've successfully authenticated"
```

- Sadece `.pub` (açık anahtar) paylaşılır; uzantısız `id_ed25519` özel anahtardır.
- İlk bağlantıda GitHub'ın host parmak izi sorulur; resmi değer
  `SHA256:+DiY3wvvV6TuJJhbpZisF/zLDA0zPMSvHdkr4UvCOqU` ise `yes`.
- Remote HTTPS ise SSH anahtarı kullanılmaz; SSH'a çevir:

```
git remote set-url origin git@github.com:metehan-ugus/EPAM.git
git remote -v
git fetch
```

**2. Kimlik**

```
git config --global user.name "Metehan Uğuş"
git config --global user.email "ugusmetehan@gmail.com"
```

**4–5. İlk yarı**

```
git status
git add git-github/i-can-win/song.txt    # "." yerine dosya yolu: commit'e sadece bu dosya girer
git commit -m "add first half of my favorite song"
git push
```

**7. Web arayüzü:** dosya → kalem ikonu → ikinci yarı → *Commit changes...* →
mesajı varsayılan `Update song.txt` yerine `finish my song` yap → *Commit directly to the main branch*.

**8. Yerele çekme**

```
git pull                  # Fast-forward
git log --oneline -3
```
