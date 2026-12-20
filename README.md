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

    python3 source/build.py source/img source/music.mp3 source/index.src.html index.html

## RSVP messages + admin
1. Run `supabase-setup.sql` in your Supabase SQL Editor.
2. Supabase → Authentication: turn OFF "Allow new users to sign up", then create one admin user.
3. Put the Project URL and anon key in `CONFIG.supabase` in `index.html` (and `source/index.src.html`).
4. Open `/admin` (or `#admin`) and sign in with the admin user.

Without Supabase the site runs in demo mode (replies stay in the visitor's own browser).
