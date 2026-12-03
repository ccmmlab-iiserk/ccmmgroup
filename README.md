# CCMM Research Group website

Static website generated from Word documents. No API key or database.

## Deploy
Create a public GitHub repository under the dedicated lab account (GitHub account names cannot contain underscores; use the actual account name). Upload the **contents** of this directory, including `.github`, to the `main` branch. In Settings → Pages → Build and deployment, select GitHub Actions. Run the workflow from Actions if necessary. The website address is displayed in the deployment job. Do not upload private data or unpublished material to a public repository.

## Update content
Download the appropriate file in `data/`, open in Word, append a record using the existing field names, and separate records with a paragraph containing `---`. Save as DOCX, then replace the file in GitHub. Keep each field in its own paragraph; do not use tables. Use ISO dates (YYYY-MM-DD), four-digit years and full https:// DOI URLs. Blank records are ignored. Each commit to main triggers a rebuild.

- `publications.docx`: publications, sorted by year; search and year filter.
- `lab-news.docx`: news, newest ISO date first.
- `current-members.docx`, `alumni.docx`, `leader.docx`: profiles; use Image: images/members/name.jpg.
- `research.docx`: research topics.
- `gallery/YYYY-MM-Event/`: upload JPG, PNG, GIF or WebP photos directly inside the album folder. No Word file needed. Use GitHub Add file → Upload files, or Git locally. Album folders appear automatically.

Images must be uploaded separately; embedded Word images are not extracted. Use exact case-sensitive relative paths. For a new member, add their photo and Word entry; for graduation, move their record to alumni. The site is public: obtain permission before publishing personal details or photographs.

## Local preview
Python 3.10+ required.
```
python -m pip install -r requirements.txt
python build.py
python -m http.server 8000 --directory _site
```
Open http://localhost:8000. Re-run build after edits. `_site` is generated; do not edit it directly.

## Migration limitations
Source: https://ccmmlab072.wixsite.com/my-site . Homepage research themes, three selected publications, group leader name and lab address were migrated. Wix subpages and original photos were inaccessible during retrieval. Current members, alumni, news and gallery are intentionally empty pending verified content. Check the publication details and supply the remaining records before launch. The layout is a new design, not a pixel-for-pixel Wix clone. No live deployment has been verified.
