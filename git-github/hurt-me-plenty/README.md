# Hurt Me Plenty

> `master` yerine bu repodaki `main` dalı kullanıldı.

## Görev

This task is performed after the previous one (Bring It On).

1. Create a storm branch and add a commit to the storm.txt file:
   ```
   Twenty ships with Norsemen braves
   Riding the northern wind
   ```
2. Add 2 more lines to storm.txt and make another commit:
   ```
   They left their shores at early dawn
   As a red sun was rising in the east
   ```
3. Return to master and create the pursuit.txt file with the text below:
   ```
   The warming sun returns again
   And melts away the snow
   The sea is freed from icy chains
   Winter is letting go
   ```
   Make a commit.
4. Mark the commit with session1 tag and go to the storm branch.
5. Rebase the storm branch so that it contains the last commit from the master.

## İlerleme

- [x] 1. `storm` dalı, `storm.txt` ilk iki satır (dosya sadece `storm` dalında; `main`'e merge edilmedi)
- [x] 2. İki satır daha, ikinci commit
- [x] 3. `main`'de [`pursuit.txt`](pursuit.txt) (`7c821aa`)
- [x] 4. `session1` tag'i (`7c821aa`)
- [x] 5. `storm` → `main` üzerine rebase (`0bffc1c`, `7ebc343`)

## Kullanılan komutlar / notlar

```
git switch -c storm
git commit -am "..."           # mevcut dosyadaki değişiklik için -a şart
git switch main
git add pursuit.txt            # yeni dosya: -a almaz, git add gerekir
git commit -m "Add pursuit.txt"
git tag session1               # bulunulan commit'e sabit isim
git switch storm
git rebase main                # storm'un commit'lerini main'in ucuna yeniden uygular
git log --oneline --graph --all --decorate
git push origin --tags         # tag'ler normal push ile gitmez
```

**Ders — `-m` / `-am`:** İkinci commit `-a` olmadan atıldığı için hiçbir şey commit'lenmedi,
`main`'e geçilemedi ve `pursuit.txt` yanlışlıkla `storm`'a commit'lendi, tag de oraya kondu.
Henüz push edilmediği için şöyle düzeltildi:

```
git tag -d session1            # yanlış yerdeki tag'i sil
git reset HEAD~1               # son commit'i geri al, dosyalar yerinde kalır
```

Commit sonrası çıktıda `[dal abc1234] ...` satırı yoksa commit atılmamıştır.
Rebase commit kimliklerini değiştirir; bu yüzden **push edilmiş** dallarda dikkatli kullanılır.
