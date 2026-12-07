GEORGIAN BAY HOCKEY LAB — FINAL WEBSITE BUILD
============================================

PAGES
- index.html       Home
- the-lab.html     The Lab / Programs
- team.html        Founders and coaches
- community.html   Midland Flyers, advertising and merch
- contact.html     Early access, coach applications, advertising and general enquiries

ASSETS / SEO
- images/          All GBHL supplied photos, renderings, logo and icons
- css/site.css     Responsive styling and mobile navigation
- js/site.js       Mobile menu, countdown, tabs and inquiry form behaviour
- sitemap.xml      XML sitemap
- robots.txt       Search engine crawling instructions
- llms.txt         Plain-language site summary
- site.webmanifest App icons and theme

CONFIRMED ADDRESS
21 Bertram Industrial Pkwy, Springwater, ON L9X 1A2
Google Maps: https://maps.app.goo.gl/iUxo5ACNrso6VTqg7
Instagram: https://www.instagram.com/georgianbayhockeylab/

DEPLOYMENT
Upload the CONTENTS of this folder to the root of the GitHub repository.
Keep css/, js/, images/ and all five HTML files side by side.
Cloudflare Pages should use the main branch, no build command, and the root directory as the output directory.

IMPORTANT BEFORE PUBLIC LAUNCH
1. The contact forms are designed but email delivery is NOT connected. Set GBHL.email or GBHL.endpoint in js/site.js after GBHL provides an inbox / form endpoint.
2. Confirm all staff titles, player affiliations, photos and permission to publish identifiable minors.
4. Confirm the final postal address against the business's official records before launch. The address above is reproduced exactly as supplied by GBHL's representative.
5. Add the website to Google Search Console and submit /sitemap.xml after launch.

The website is a static HTML/CSS/JS build and does not require Wix or a framework build step.


December 2026 update: static website files are ready to upload to the repository root. Cloudflare Pages does not need build.py. Keep images/, css/ and js/ folders at the same level as index.html.

CONTACT FORMS
The contact forms are configured for gbayhockeylab@gmail.com. Submitting a form opens the visitor's default email app with the enquiry pre-filled; the visitor must press Send. For true direct web-form delivery without an email app, connect a form service such as Formspree/Basin and configure its endpoint in js/site.js.
