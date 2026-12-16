# Meridian Outfitters — Remediation Matrix

| Finding | Risk | Concrete Control | Priority |
|---|---|---|---|
| Exposed `/config.php.bak` with DB & SHA-1 creds | Critical | Delete `/config.php.bak` from web root, block `*.bak` in Nginx, rotate PostgreSQL password, and migrate `nharper-adm`/`svc-ci` to Okta SSO with bcrypt/Argon2. | P0 |
| Exposed `/deploy/.git` repository | Critical | Remove `.git` from web root (`/deploy/`), add `location ~ /\.git { deny all; }` in Nginx, and disable directory autoindex. | P0 |
| Hardcoded Base64 debug credential in `status.html` | High | Strip `debug-token` HTML comments from `status.html`, rotate `nharper-adm` Grafana debug credential, and enforce VPN/ACL restriction on internal status pages. | P0 |
| Unauthenticated `/monitoring/dashboard.json` | High | Place `/monitoring/` behind Okta SSO authentication and redact internal LAN CIDR mappings from public widgets. | P1 |
| Sensitive metadata in public PDFs | Medium | Add an automated `exiftool -all= ` metadata-stripping step to the document publishing pipeline before upload. | P1 |
| Verbose `X-*` headers & EOL `PHP/7.4.29` | Medium | Upgrade PHP to a supported 8.x release, set `server_tokens off;`, and strip `X-Powered-By`, `X-App`, `X-Build-Pipeline`, and `X-Content-Author` at the reverse proxy. | P1 |
| Homepage CMS meta tags & `TODO` comments | Low | Strip HTML comments and generator meta tags in the CI/CD build step (`meridian-web-main`). | P2 |
| Phishing & Vishing Susceptibility (15.0% / 10.0% submit) | High | Enforce FIDO2/WebAuthn phishing-resistant MFA on Okta & GitLab, mandate quarterly phishing simulations tracked in the security metrics dashboard, and require out-of-band directory callbacks for voice requests. | P1 |
