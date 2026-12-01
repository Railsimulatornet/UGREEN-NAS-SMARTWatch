# Release-Pakete / Release packages

Version, Dateiliste und Dateinamen stehen in `release.json`. Versionsangaben in den dort genannten Skripten und der README müssen dazu passen. Aktive Konfigurationen gehören nicht in das Paket.

Version, file list and asset names are defined in `release.json`. The listed script and README version markers must agree. Never package active configurations.

```text
python scripts/build_release.py --check
python scripts/build_release.py --output dist
```

Die Prüfung baut zweimal, vergleicht alle Paketdateien und führt die Regressionstests gegen die entpackten Skripte aus. `BUILDINFO.json` enthält Quell-Commit und Dateiprüfsummen; `SHA256SUMS` prüft die fertigen Downloads lokal und wird nicht als zusätzlicher Release-Anhang hochgeladen.

The check builds twice, compares every payload file and runs regressions against the extracted scripts. `BUILDINFO.json` records the source commit and file hashes; `SHA256SUMS` verifies the completed downloads locally and is not uploaded as an additional release asset.

Für 5.03 fügt der Paketbau die geprüfte Ergänzung vor das bisherige Handbuch. Dazu wird Poppler (`pdfunite`, `pdfinfo`, `pdftotext`) benötigt. Die Veröffentlichung von v5.03 erfolgt nur nach erfolgreichem Paketbau auf main. Keine bestehenden Tags oder Assets ersetzen. Ein Merge ändert keine produktive Installation.

For 5.03, the package builder prepends the reviewed supplement to the existing manual. Poppler (`pdfunite`, `pdfinfo`, `pdftotext`) is required. Publication of v5.03 follows successful package verification on main. Do not replace existing tags or assets. A merge does not deploy a production service.
