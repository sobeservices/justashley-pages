# Just Ashley Website

Production: https://ashleymolnar.com/
Cloudflare Pages: https://ashleymolnar.pages.dev/
Ashley owns the hosting account; this repository contains public static assets only.

## Updates
Edit HTML, CSS and assets, then run `bash scripts/build-pages.sh`.
Push approved changes to main. GitHub Actions validates and packages the
site, then deploys to the existing Ashley-owned Pages project and checks the pages.
The workflow requires the repository Actions secret ASHLEY_CLOUDFLARE_PAGES_TOKEN
(a Cloudflare API token scoped to Ashley's account and Cloudflare Pages edit).
Never commit the token or paste it into chat. Use GitHub's Actions secrets UI.
Failed and successful runs appear under Actions. Rollback is available from
Cloudflare Pages Deployments. The old GitHub Pages CNAME is retained as a fallback
but is excluded from the Cloudflare deployment package.

The contact form currently uses the GoldenK9 inquiry endpoint. Transactional
email delivery and independent backend ownership are separate outstanding tasks.
