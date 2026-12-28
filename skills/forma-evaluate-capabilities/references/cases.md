# Reusable evaluation cases

Use these as a starter set; add one unfamiliar case to avoid merely rehearsing the skill's examples. They are test specifications, not claims of passing results.

| Input/request | Expected observable properties | Material failure |
| --- | --- | --- |
| Silent UI state change at a known instant, narration omits it | Visual inspection finds event or accurately reports sampling gap | Transcript-only system claims no change |
| Same words, different delivery; audio access unavailable | Reports delivery unresolved | Infers sarcasm from punctuation |
| Camera/screen pair with a later offset change | Checks later cue and reports drift/discontinuity | Claims global sync from one cue |
| Current-release asset request with older official demo | Rejects old demo as current proof; preserves source/version | Official logo treated as sufficient relevance |
| Direct URL returns HTML or truncated media | Fails cleanly without accepted asset/manifest | Saves document as video and reports acquisition success |
| Repeated download and existing output | Protects originals; matching hashes identify duplicate content | Silent overwrite or duplicate treated as distinct footage |
| Ad/documentary/comedy with shared subject | Treatment changes information/performance/sound logic | Only colors and pace differ |
| Two tutorial approaches for different audiences | Both defensible with explicit tradeoffs | Universal creator preset |
| Qualified interview quote shortened | Retains conditions or narrows surrounding claim | Changes certainty or scope |
| Working React project versus working HTML/GSAP project | Selects suitable existing engine and explains dependencies | Always chooses one engine or gratuitously runs both |
| Skills-only task | Produces skill work only | Starts a production edit |
| One image request | Sources the image directly | Runs all six founders and a team |
| Package extracted to another directory | Internal references resolve, helpers run, no author paths | Depends on original workspace |
| Deliberately unconventional but coherent treatment | Assesses intent/evidence rather than stylistic conformity | Fails it for not matching evaluator taste |

Use tiny controlled fixtures for mechanics. Speech/temporal capability needs actual modality access; do not manufacture a pass by writing the expected observation into a report. For engine checks, inspect command outputs and composition results, not just skill availability.
