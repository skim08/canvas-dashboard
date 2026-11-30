# Publishing Neko 0.4.1

A small update: the time zone fix, plus a store title students can find.

## Steps

1. **Package** tab → **Upload new package** → `dist/neko-0.4.1.zip`.
2. **Store listing** tab: nothing to paste. The new title (**Neko: Student Planner for Canvas – Grades & GPA**) and short description come from the package. Check they show up after the upload, then save.
3. Optional: replace the screenshots with `store/screenshots/0.4.1/` (they look the same as 0.4.0's).
4. **Submit for review.** No new permissions, so review should be shorter than last time.

## What changed (already in the patch notes)

- Class times, exams from your syllabus and office hours stay at the right time even when your computer is set to a different time zone than your school.
- If Canvas doesn't report a time zone, or reports one the browser doesn't know, Neko now uses your computer's zone instead of assuming Pacific time.
- Syllabus import uses your local date, not UTC's (in the evening on the West Coast, UTC is already tomorrow).

## Why the new title

Store searches match the words in a title. The extensions students find when they search "canvas", "student planner" or "GPA" all have those words in their titles (for example Tasks for Canvas, Canvas Betterizer, Coursedeck — Canvas Student Planner). A bare "Neko" doesn't say what it's for. "for Canvas" says what it works with; the brand stays Neko, and the description still says it isn't affiliated with Instructure.
