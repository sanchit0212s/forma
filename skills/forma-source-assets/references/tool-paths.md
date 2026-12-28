# Acquisition paths

Use the browsing/search tools available on the host to find and inspect the actual landing page. Record the original source and any direct media URL revealed by the page or its authorized interface. Do not guess CDN paths and report them as discovered.

For a direct public asset, use the bundled helper:

```text
python3 <skill>/scripts/fetch_asset.py <media-url> --landing-page <source-page> --publisher <name> --purpose <beat-or-claim> --kind video --out assets/demo.mp4
```

Use `--kind image` or `audio` as appropriate. Add `--rights` and `--rights-url` only for evidence actually found. Defaults mark rights unclear. The helper has a size limit, download timeout, HTTP(S)-only redirects, checksum, media probe and bounded decode check. It never overwrites an existing file. Query strings are omitted from stored URLs to avoid persisting signed tokens; record reproducible landing-page context separately. No cookies or account credentials are handled.

The adjacent `.asset.json` remains `acquired` and `content_inspection: not_performed` after a successful run. View/listen/analyze the file, record coverage, then update inspection/selection separately. Matching content hashes identify duplicates; don't treat another filename as a distinct source. The first three seconds decoding successfully does not prove the entire video is intact.

For platform media, use a source-provided download or a supported authorized connector. A watch-page URL is not a direct file. For supported sites, yt-dlp is an additional available path: inspect metadata first, use explicit output/no-overwrite and preserve source/rights context. This helper itself intentionally rejects HTML/JSON errors and unsupported content. When no supported download exists, retain a candidate with its blocker and use another asset or capture if appropriate. No DRM bypass or universal platform downloader is provided.

For website material, use the host's actual browser/capture capability. Check still capture, continuous video capture and audio independently. Do not imply that browser automation proves recording works. Preserve necessary context and remove unrelated private account details. A reconstruction is illustrative, not a record of real product behavior.

Use `forma-analyze-media` for video content inspection. Do not acquire media merely to bypass a display restriction; acquisition must serve the authorized asset workflow and respect host constraints.
