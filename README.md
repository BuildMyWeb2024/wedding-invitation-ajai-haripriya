# Ajai A & Haripriya S — Wedding Invitation

A single-page animated wedding invitation: wax-sealed envelope intro, scratch-to-reveal date, countdown,
events, story, photo gallery with slideshow, venue map, background music, RSVP form and a private admin page.

## Deploy
Static site — upload the repo to Netlify, Vercel or GitHub Pages. `index.html` is fully self-contained
(photos and music are embedded).

## Edit
All names, dates, venue, pre-wedding photos and settings are in the `CONFIG` block at the top of the
`<script>` in `index.html`.

To change photos or music, edit files in `source/` and rebuild:

    sh source/build_all.sh      # builds index.html (pink, main) and blue/index.html (sky blue, at /blue)

## Two themes
`/` is the pink edition, `/blue` is the sky-blue edition. Both are built from the same `source/index.src.html`
(`source/make_blue.py` hue-shifts every pink colour to sky blue), so edit once and run `build_all.sh`.
The previous envelope intro is kept in `source/variants/intro-envelope.html`.

## RSVP messages + admin
1. Run `supabase-setup.sql` in your Supabase SQL Editor.
2. Supabase → Authentication: turn OFF "Allow new users to sign up", then create one admin user.
3. Put the Project URL and anon key in `CONFIG.supabase` in `index.html` (and `source/index.src.html`).
4. Open `/admin` (or `#admin`) and sign in with the admin user.

Without Supabase the site runs in demo mode (replies stay in the visitor's own browser).


## Editions and routes (updated)
- `/` is the main site (sky-blue edition). `/pink` is the pink edition. Old `/blue` redirects to `/`.
- One shared admin at `/admin` (quick code login). `/pink/admin` redirects there.
- Rebuild both with `sh source/build_all.sh`.

## Visitor tracking
- Counts total visits, unique visitors (random id in the browser), visits per day and hour, scroll depth, music played, and who opened but did not RSVP. No IP or location is stored.
- Send guests a personal link `https://wedding-invitation-ajai-haripriya.vercel.app/?g=Name` (make one in Admin, Visitors tab) so their name shows.
- Data lives in Supabase tables `wedding_visitors` and `wedding_visit_log`, read only through `wedding_analytics(code)`.
