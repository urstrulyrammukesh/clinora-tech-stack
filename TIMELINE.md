# Build timeline

66 commits from 2026-11-25 to 2026-11-27 (from `git log`).

| Date | What was added |
|---|---|
| 2026-11-25 | Clinora: AI clinic receptionist website (first version) |
| 2026-11-25 | Move emergency button to a floating spot, compact Style dot, language in corner |
| 2026-11-25 | Harden payments for real money |
| 2026-11-25 | Remove section numbers from headings and labels |
| 2026-11-25 | Rename demo clinic to Clinora Medical Center |
| 2026-11-25 | Add accounts, university doctor search, helplines, live map person and Bookworm |
| 2026-11-25 | Profile photos, online hours, new hero image, and block private files |
| 2026-11-25 | Add video calls, Food Scan, and a professional interactive books image |
| 2026-11-25 | Add ☰ menu, doctor reviews with emoji and safe GIF stickers, and work photos |
| 2026-11-25 | Prepare for launch: installable app, Play Store kit, legal pages, hosting |
| 2026-11-26 | Add a guided tour for new visitors |
| 2026-11-26 | Add Clinora company overview PDF and founder link |
| 2026-11-26 | Chat: friendly fallback to quick replies when the AI is unavailable |
| 2026-11-26 | Add light/dark mode with a sun and moon toggle |
| 2026-11-26 | Notification bell, chat wallpapers, Google/Facebook/X login, change password, doctor and patient videos, Food Scan video mode |
| 2026-11-26 | Forgot password: one-time email reset link (30 min), works with any SMTP service |
| 2026-11-26 | Doctor verification: registration check by clinic admin, ✓ Verified badge |
| 2026-11-26 | Reminders: medicine, appointment and check-up reminders in the bell, pop-up and email; automatic reminders for bookings |
| 2026-11-26 | Report button and blocking: report profiles, reviews, videos and chats; admin can remove, hide or suspend |
| 2026-11-26 | Database backups: automatic daily backups, admin download, cloud copy (R2/B2/S3), restore command |
| 2026-11-26 | Go-live: launch check command, admin setup code, no demo data or reset on the live site, go-live guide |
| 2026-11-26 | Email confirmation: confirm link on sign-up; messaging, reviews, uploads and doctor profiles need a confirmed email |
| 2026-11-26 | Book real doctors: doctors set days, hours, break, visit length, types and fee; patients book free slots with reminders |
| 2026-11-26 | Speed and security: gzip home page (393 KB to 120 KB), map library loads only when needed with integrity check, image caching, strict Content-Security-Policy with nonce |
| 2026-11-26 | Phone and computer notifications (Web Push): alerts arrive even when Clinora is closed; encrypted, VAPID-signed, auto-cleanup |
| 2026-11-26 | Public doctor pages (/doctor/<id>-<name>) for sharing and Google, with reviews, booking button, schema.org data and sitemap |
| 2026-11-26 | Directory filters (specialty, verified, book online, online now, open now, video, rating, sort) and family members for bookings and reminders |
| 2026-11-26 | Prescription photo to medicine reminders (AI reads it, you check every line), and end dates for medicine courses |
| 2026-11-26 | Admin statistics: patients, doctors, visits, messages, reviews, reminders, weekly charts, top doctors and cities |
| 2026-11-26 | Automatic tests: 21 end-to-end test groups with a real server (accounts, booking, reminders, moderation, push, backups, security) |
| 2026-11-26 | Run the tests on GitHub on every push |
| 2026-11-26 | Accessibility: skip link, visible keyboard focus, names for every form field and switch; uptime monitoring guide |
| 2026-11-26 | Company paper updated (32 pages: new features page, 27 tables, roadmap), legal review checklist |
| 2026-11-26 | Visit flow: Join video visit button, doctor writes a printable prescription, one-tap reminders from it, review request after the visit |
| 2026-11-26 | Online payment to doctors: pay when booking (Razorpay Route split, demo mode without keys), 15-minute hold, automatic refunds, admin payout accounts |
| 2026-11-26 | Clinora on WhatsApp: signed webhook, AI assistant that finds real doctors with booking links, keyword menu without AI, emergency reply |
| 2026-11-26 | SMS and WhatsApp reminders: confirmed mobile numbers (one-time code), MSG91 / Twilio / WhatsApp template, visit reminders by SMS |
| 2026-11-26 | Clinic queue tokens: patients check in from their phone, doctor calls next, turn alerts, walk-ins, waiting-room TV screen |
| 2026-11-26 | Health records folder: encrypted uploads (AES-256-GCM), share one file with one visit's doctor, auto-expiring access, included in backups |
| 2026-11-26 | Cheaper medicines (brand to generic / Jan Aushadhi, also from prescriptions) and voice input in chat and search |
| 2026-11-26 | Play Store: app shortcuts (book, visits & reminders), updated data-safety answers and health-apps declaration |
| 2026-11-26 | Clinics with several doctors: clinic invites doctors by email, accept/leave, clinic page lists each doctor with their own calendar |
| 2026-11-26 | Doctor dashboard (visits, no-show rate, online earnings, ratings, weekly chart) and invite links (doctor links open doctor sign-up, inviter is thanked) |
| 2026-11-26 | Launch check covers health-records key, WhatsApp and SMS; README lists the new features |
| 2026-11-26 | Update Clinora: latest features and 33-page company paper |
| 2026-11-26 | Link to clinora-tech-stack (how Clinora is built) |
| 2026-11-26 | Faster on phones: light effects by default on phones and slower devices, no blur, animations pause in background tabs, less server polling, images 545/708 KB to 150/121 KB |
| 2026-11-26 | Phone app interface (installed app only): splash screen, app home with search and quick actions, next visit and reminder, emergency button, bottom tabs |
| 2026-11-26 | Live queue tracking link (no login, shareable on WhatsApp) and busiest hours/days chart for doctors |
| 2026-11-26 | Patient history for doctors (EHR lite: visits, diagnoses, medicines, shared reports, private notes) and printable receipts |
| 2026-11-26 | Doctor page designs: Midnight, Clean, Warm, Royal and Fresh themes for each doctor's public page |
| 2026-11-26 | README: banner, live demo link, badges, how-it-works, architecture and booking diagrams, latest features |
| 2026-11-26 | Company paper: 34 pages with the live app and clinic tools page |
| 2026-11-26 | README: real screenshots, interactive 3D logo (STL) and map; animations un-pause on any touch |
| 2026-11-26 | 3D logo: the cross is one clean solid (no flicker), bolder shape |
| 2026-11-27 | 3D logo: cross sunk into the tile so no surfaces overlap (fixes dark patches in viewers) |
| 2026-11-27 | 3D logo opens at a 3/4 angle |
| 2026-11-27 | Link previews: full-address og:image (WhatsApp/LinkedIn show the picture); hero image downloads once |
| 2026-11-27 | Security: CodeQL scanning, Dependabot, SECURITY.md; CHANGELOG for v1.0.0 |
| 2026-11-27 | Security audit 1.1.0: CSP exact-file allow-list, AI chat rate limit, dependency fixes, threat model; anonymous visitor stats; data survives free-hosting deploys; coverage, Bandit and pip-audit in CI; demo GIF, templates, CONTRIBUTING |
| 2026-11-27 | Translate the visitor statistics panel into all 8 built-in languages (closes #4) |
| 2026-11-27 | Merge pull request #7 from urstrulyrammukesh/translate-visitor-stats |
| 2026-11-27 | Two-factor login for clinic staff (closes #6) |
| 2026-11-27 | Merge pull request #8 from urstrulyrammukesh/admin-2fa |
| 2026-11-27 | Map: exact GPS + accuracy circle, follow me with compass, routes with travel times, live location sharing, search by doctor/hospital name |
| 2026-11-27 | Merge pull request #9 from urstrulyrammukesh/map-upgrade |
