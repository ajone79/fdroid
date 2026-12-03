# Ajay's F-Droid repo

Repo address (add in F-Droid → Settings → Repositories): https://ajone79.github.io/fdroid/repo

- `apps.txt` lists the app repos. Every `.apk` on each one's latest GitHub Release is published here.
- The workflow runs hourly (and on demand from the Actions tab), builds the signed index with fdroidserver and deploys to GitHub Pages.
- Secrets needed: `FDROID_KEYSTORE_B64` (base64 PKCS12 keystore, alias `repokey`) and `FDROID_KEYSTORE_PASS`. Keep a copy of the keystore: losing it means everyone has to re-add the repo.
- To add an app: add its `owner/repo` line to `apps.txt`. The repo must be public and publish APKs as release assets, with a rising versionCode.
