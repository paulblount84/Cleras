# Paul Blount, LCSW: website

Static site (plain HTML/CSS/JS, no dependencies). Hosts anywhere: Cloudflare Pages, Netlify, GitHub Pages, etc.

## Edit & rebuild
1. Edit `CFG` at the top of `build.py` (domain, phone, email, license number, booking link).
2. `python3 build.py` regenerates every page, `sitemap.xml` and `robots.txt`.
3. Add your photo as `assets/paul.jpg` and swap it into the placeholder in `about.html` (search `portrait` in `build.py`).

## Before launch checklist
- [ ] Real phone, email, domain (currently placeholders)
- [ ] Booking link (SimplePractice, Jane, Calendly...) in `booking_url`
- [ ] LCSW license number (`license_no`)
- [ ] About page: your story, training, modalities
- [ ] Confirm fees / insurance wording on FAQ
- [ ] Have privacy page reviewed; submit `sitemap.xml` to Google Search Console and claim Google Business Profile
