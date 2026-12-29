# ChatGPT independent Quran event/non-event partition — validation certificate

**Branch:** `audit/chatgpt-independent-review`  
**Scope:** All 114 surahs, 6,236 canonical verses.  
**Method:** 12 sequential ten-surah batches (final batch covers Surahs 111–114), with verse-level semantic disposition, event-heading reconciliation, and separate main/supporting verse placement.

## Final partition

| Category | Unique verses |
|---|---:|
| Event (historical/terrestrial and separately marked eschatological scenes) | 2,609 |
| Non-event (general doctrine, law, exhortation, supplication, recurring descriptions, summaries, etc.) | 3,627 |
| **Total** | **6,236** |

## Global mechanical validation

| Test | Result |
|---|---:|
| Event references | 2,609 lines / 2,609 unique |
| Non-event references | 3,627 lines / 3,627 unique |
| Duplicate references within event list | 0 |
| Duplicate references within non-event list | 0 |
| Event/non-event overlap | 0 |
| Missing canonical verse references | 0 |
| Out-of-range references | 0 |
| Parable/metaphor register | 91 unique refs |
| Parable refs absent from non-event complement | 0 |

**Coverage equation:** 2,609 + 3,627 = 6,236.

## Batch-by-batch totals

| Batch | Surahs | Canonical verses | Event | Non-event |
|---:|---|---:|---:|---:|
| 01 | 1–10 | 1,473 | 406 | 1,067 |
| 02 | 11–20 | 1,010 | 519 | 491 |
| 03 | 21–30 | 986 | 468 | 518 |
| 04 | 31–40 | 749 | 333 | 416 |
| 05 | 41–50 | 457 | 150 | 307 |
| 06 | 51–60 | 488 | 258 | 230 |
| 07 | 61–70 | 256 | 79 | 177 |
| 08 | 71–80 | 381 | 223 | 158 |
| 09 | 81–90 | 243 | 107 | 136 |
| 10 | 91–100 | 114 | 35 | 79 |
| 11 | 101–110 | 59 | 28 | 31 |
| 12 | 111–114 | 20 | 3 | 17 |
| **Total** | **1–114** | **6,236** | **2,609** | **3,627** |

## Final integrated outputs

- `quran_events_chatgpt.md` — integrated event list; historical and eschatological sections remain distinct; মূল আয়াত / সমপর্যায়ের আয়াত formatting retained.
- `quran_non_events_chatgpt.md` — integrated non-event complement.
- `quran_parables_chatgpt.md` — separate parable/metaphor/ambiguous-illustration register; every listed reference is also in the non-event complement.
- `AUDIT_BATCH_01.md` through `AUDIT_BATCH_12.md` — verse-level reasoning and source-index correction ledgers.
- `BATCH_01_*` through `BATCH_12_*` — per-batch outputs.

## Scope and limitations

1. This certificate verifies the binary reference partition and reference integrity. It does not claim unanimous tafsir agreement on every interpretation.
2. Names, dates, locations and sabab al-nuzul identifications not stated in the Qur'anic text are explicitly treated as contextual/traditional identifications, not direct Qur'anic wording.
3. Future judgment scenes are separated from past historical chronology.
4. The original repository-wide `quran_events_minified.md` and generated source files were **not overwritten**. The integrated ChatGPT outputs are independent corrected lists on the audit branch.
5. A mechanical coverage pass proves every canonical verse appears exactly once in the binary partition; semantic judgments remain those documented in the 12 audit ledgers.

**Status:** All 12 batches complete; integrated partition mechanically validated.
