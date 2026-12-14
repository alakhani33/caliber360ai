# CALIBER360 Website V2.0

Extract this ZIP into a new folder. Open that folder (the one containing index.html and CNAME) in VS Code and launch Live Server at its root. Do not open index.html via file://. The site uses root-relative paths.

## Review before deployment
- Homepage carousel: previous, next, pause, play, all five destinations.
- Navigation and footer on all 12 pages, including narrow mobile view.
- Hospital: facility selection, matching, strategic discovery, AI gateway with your authorized token.
- Ambulatory: data loading, filters, tabs, maps and patient origin.
- CareSignal: both demonstrations and interactive controls.
- Collaboration: submit one authorized test inquiry and verify receipt in Google Sheet; original endpoint and field names retained. Existing interest values retained for backend compatibility.
- Research: review attribution, modeled associations and scenario assumptions; confirm public distribution permission for the included original PDF.
- LinkedIn: verify company ID link resolves publicly.

## Deployment
Back up current GitHub branch or create a release tag. Copy the contents of this package into the repository root, preserving CNAME and directory names. Review git diff, commit to a test branch first, then merge when satisfied. No live deployment was performed.

## Maintenance
Shared CSS: assets/site.css. Shared navigation/footer templates: assets/shell-header.html and assets/shell-footer.html. Edit templates then run python tools/update_shell.py from the repository root to regenerate static markup. Existing analytical JS, data and CSS files are unchanged. Application-specific layout and internal tabs remain intact. Carousel uses lightweight original CSS graphics rather than external stock photos. Existing page content retained except collaboration copy and site navigation/footer. New /collaborate/ and /research/ routes; /nerds5/ remains a functional legacy entry point.

## Validation limits
Static internal root links and shared shell presence checked; original non-HTML files byte-compared; carousel JavaScript syntax checked. Full browser interaction, external CDN availability, Google form delivery and authenticated AI calls require local testing. No live form submissions or API calls made.
