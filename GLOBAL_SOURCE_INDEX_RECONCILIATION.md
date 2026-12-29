# Whole-Qur'an source-index reconciliation — independent ChatGPT output

Date: 2026-12-29  
Branch: `audit/chatgpt-independent-review`

## Purpose

Compare the original generated event-reference file `quran_event_verses.md` with the integrated independent event list `quran_events_chatgpt.md`. This is a reference-level comparison, not a rewrite of the original 231 headings.

## Mechanical comparison

- Original source-index reference lines: **4,583**
- Original source-index unique references: **4,576**
- Repeated reference lines in original source index: **7**
- Independent integrated event references: **2,609 lines / 2,609 unique**
- Original references not retained as event references: **2,012**
- New event references not present in the original source index: **45**

Interpretation:
- The 2,012 references are not automatically missing from the whole-Qur'an classification. They are references from the old event index that the independent classification moved to non-event, parable, general doctrine, or another non-bounded category.
- The 45 additions are event/future-scene references found during the independent full-surah reviews but absent from the old event index.
- The integrated binary partition was separately checked: 2,609 event + 3,627 non-event = 6,236 canonical verses; zero overlap, zero missing references, zero duplicates and zero out-of-range references.

## New event references absent from the original source index

The following 45 references appear in the independent integrated event list but not in the original source event file:

- 4:110–111
- 7:153
- 8:15–16
- 8:45–46
- 18:107–108
- 19:38–40
- 19:93–95
- 20:55
- 20:127
- 22:28–29
- 24:19
- 27:86
- 28:61, 28:67
- 30:43–45
- 32:25
- 34:22
- 39:30–31
- 42:22
- 44:40
- 46:5
- 47:28
- 57:10
- 59:7
- 70:2–3
- 75:1–2, 75:20–21
- 77:15
- 88:25–26

Range notation above is compact; each verse within each listed range is a separate reference.

## Original source-index duplicate lines

The source file has 7 repeated reference lines (within the same original event heading or range structure). These must be reviewed before any source-index rewrite:

- 91:13 — event 33
- 17:101 — event 77
- 20:77 and 20:78 — event 78
- 4:154 — event 85
- 38:18 and 38:19 — event 101

## Integration safeguards

1. Do not overwrite `quran_event_verses.md`, `quran_events_minified.md`, or `quran_non_event_verses.md` automatically.
2. Preserve each event's **মূল আয়াত** and **সমপর্যায়ের/সহায়ক আয়াত** roles when editing headings; do not flatten every supporting reference into a main verse.
3. Keep past historical/terrestrial events distinct from future eschatological scenes.
4. Mark traditional identities, dates, locations, and sabab al-nuzul reports as external/contextual when not explicit in the Qur'anic text.
5. Apply the 2,012 removals and 45 additions only after each affected heading is semantically reviewed. A raw set difference alone cannot determine which heading or role a reference should occupy.

## Status

- Whole-Qur'an binary event/non-event partition: **mechanically validated**.
- Whole-Qur'an original-source-index reconciliation: **reference comparison completed; heading-by-heading integration remains pending**.
- Original 231-heading index: **unchanged**.
