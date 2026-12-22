# L1 · How to check the pages

[Result](result.md) · [Register and edition links](../../SOURCES.md)

Use the public readers for the editions below. For a blind check, give each reader just the page images and ask for the place, date, time and uncertain characters before showing the CSV or the other edition. The WebP image numbers indicate positions in the digital reader.

| Edition | What to inspect | First reader | Second reader |
| --- | --- | --- | --- |
| P1928 | [010](https://djvu.online/jpg1/l/y/L/lyL8YWrd7EEmr/010.webp), top left, and [013](https://djvu.online/jpg1/l/y/L/lyL8YWrd7EEmr/013.webp), right column below Fig. 7 | col. 534 · 0 ч. 42 м. | col. 534 · 0 ч. 42 м. |
| B1994 | [013](https://djvu.online/jpg1/b/G/O/bGODRDvPAfOy6/013.webp), second paragraph under the explosions heading, [014](https://djvu.online/jpg1/b/G/O/bGODRDvPAfOy6/014.webp) and [286](https://djvu.online/jpg1/b/G/O/bGODRDvPAfOy6/286.webp) | p. 12 · 0ч42мин | p. 12 · 0ч42мин |
| R2024 | [PDF page 3](https://gpimo.nas.gov.ua/sites/default/files/2024-1_63-76.pdf#page=3), first two columns, middle group | p. 65 · 0 год 43 хв | p. 65 · 0 год 43 хв |

Each row represents two separate AI transcriptions of the same image. For the possible evening variant the lead reader and a separate AI reader both read 22:15 on [G2009, p. 85](https://gpimo.nas.gov.ua/sites/default/files/2009-2_81-91.pdf#page=5). The lead reader had seen the seed. N2002 had only indexed text. Search for `кулл (0 ч 42 мин)` on printed p. 17 and compare the bibliography on p. 20. The two text readings agree on 0 ч 42 мин.

## Retrieval and display

PowerShell from the repository root, curl 8.23.0, Poppler 26.11.0. These commands use the public image links from [Priroda](https://djvu.online/file/lyL8YWrd7EEmr) and [Catastrophes](https://djvu.online/file/bGODRDvPAfOy6). The remaining images check the article heading, continuation, Popov passage and book notes. Open the WebPs at native size.

```powershell
New-Item -ItemType Directory -Path scratch/tmp/pdfs -Force | Out-Null
foreach ($i in 8,9,10,13,14,22) {
    $page = '{0:000}' -f $i
    curl.exe -fLsS --max-time 60 "https://djvu.online/jpg1/l/y/L/lyL8YWrd7EEmr/$page.webp" -o "scratch/tmp/pdfs/P$i.webp"
}
foreach ($i in 13,14,15,286) {
    $page = '{0:000}' -f $i
    curl.exe -fLsS --max-time 60 "https://djvu.online/jpg1/b/G/O/bGODRDvPAfOy6/$page.webp" -o "scratch/tmp/pdfs/B$i.webp"
}
```

Save the [R2024 table PDF](https://gpimo.nas.gov.ua/sites/default/files/2024-1_63-76.pdf), [G2009 article](https://gpimo.nas.gov.ua/sites/default/files/2009-2_81-91.pdf) and [K2025 English copy](https://pdfs.semanticscholar.org/3512/d79c5634aeffd788adcfee1eb69c6163fe06.pdf) as `R.pdf`, `G.pdf` and `K.pdf` in the same directory. The journal returned HTTP 403 for the direct K2025 download. For R and G, certificate validation failed on this machine. The two public PDF reads used curl's `--insecure --proto "=https"` options for those requests only. Treat their origin as unauthenticated. Indexed text also contains the 43 but loses the table layout. Prefer a trusted copy for replication.

```powershell
pdftoppm -f 3 -l 3 -r 155 -png -singlefile scratch/tmp/pdfs/R.pdf scratch/tmp/pdfs/R3
pdftoppm -f 4 -l 4 -r 105 -png -singlefile scratch/tmp/pdfs/R.pdf scratch/tmp/pdfs/R4
pdftoppm -f 11 -l 12 -r 105 -png scratch/tmp/pdfs/R.pdf scratch/tmp/pdfs/ref
pdftoppm -f 5 -l 5 -r 115 -png -singlefile scratch/tmp/pdfs/G.pdf scratch/tmp/pdfs/G5
pdftoppm -f 6 -l 6 -r 112 -png -singlefile scratch/tmp/pdfs/K.pdf scratch/tmp/pdfs/K6
Get-FileHash -Algorithm SHA256 -Path scratch/tmp/pdfs/*.webp,scratch/tmp/pdfs/*.pdf
```

SHA-256 of the inputs bearing the disputed minute, 22 December 2026. A changed hash calls for another visual check. It does not by itself indicate a change of wording.

```text
9CB54359C2D8CC261898F6678C8C5D945297955D4B108095DFDFCEAF365C42D7  P13.webp
650108228F8AB4C5D010C93DE469C49F20DB77A113618AB6DD0C8F7DB7715B90  B13.webp
E3070EFA554A74090F98D4AB29B7AD81D2B71E20C52AEA16DE1842CEEA01E4C0  R.pdf
```

All rights remain with the respective owners. The patch contains only short extracts, references and observations. Keep downloads out of version control.
