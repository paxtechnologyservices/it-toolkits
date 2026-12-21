# PTS IT Toolkits Site (toolkits.paxtechnologyservices.com)

Static GitHub Pages site for PTS B2B IT governance, procurement, SOW, and AI vendor due diligence toolkits.

## Repository & Publishing Setup
1. Create the public GitHub repository `paxtechnologyservices/it-toolkits`.
2. Push this directory to `main`.
3. In GitHub repository Settings -> Pages:
   - Source: Deploy from a branch
   - Branch: `main`, Folder: `/docs`
   - Custom domain: `toolkits.paxtechnologyservices.com` (enable Enforce HTTPS once DNS propagates)
4. Add a DNS `CNAME` record:
   - Host: `toolkits`
   - Target: `paxtechnologyservices.github.io`
5. Verify `toolkits.paxtechnologyservices.com` in Google Search Console and submit `https://toolkits.paxtechnologyservices.com/sitemap.xml`.

## Local Build
```bash
python3 site/build.py
```
