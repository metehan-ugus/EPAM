# Hardcore

İkinci repo: [`metehan-ugus/EPAM-hardcore`](https://github.com/metehan-ugus/EPAM-hardcore)

## Görev

This task is carried out immediately after the previous one (Hurt Me Plenty).

1. Make a push of your repository and make sure all commits are on github.
2. Make a new repository on github.
3. Change the remote repository into the local one so that fetch and push come to to the new repository that was created in the previous step.
4. Make a push and make sure that the second repository on the github looks the same as the first.
5. Return the remote settings to their initial state: pull and push of the first local repository lead to one remote repository on the github.

## İlerleme

- [x] 1. Tüm dallar ve `session1` tag'i `EPAM`'de
- [x] 2. `EPAM-hardcore` (public, boş) oluşturuldu
- [x] 3. Remote `EPAM-hardcore`'a çevrildi
- [x] 4. Push; iki repodaki dallar ve tag aynı commit'leri gösteriyor
- [x] 5. Remote tekrar `EPAM`

## Kullanılan komutlar / notlar

```
git push origin --all                  # tüm dallar
git push origin --tags                 # tüm tag'ler
git remote set-url origin git@github.com:metehan-ugus/EPAM-hardcore.git
git remote -v
git push origin --all
git push origin --tags
git ls-remote --heads --tags origin    # uzak repodaki dallar/tag'ler ve commit'leri
git remote set-url origin git@github.com:metehan-ugus/EPAM.git
git fetch
```

- Yeni repo **tamamen boş** açılmalı (README/.gitignore/license yok); yoksa geçmişler uyuşmaz ve push reddedilir.
- İki repoyu karşılaştırmanın kesin yolu: iki `git ls-remote` çıktısı birebir aynı mı.
- `git push --all` dallar için upstream (takip) ayarlamaz; `git status -sb` o dallarda ahead/behind göstermez.
