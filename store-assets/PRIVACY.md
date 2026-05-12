# Privacy Policy — Bulk Request Indexing for Search Console

_Last updated: 2026-05-12_

## Short version

This extension does not collect, transmit, sell, or share any personal
information. Everything you type or paste into the popup stays inside your own
browser.

## What the extension stores locally

The extension uses `chrome.storage.local` to remember, on your device only:

- The list of URLs you pasted into the popup
- The two timing settings (Inspect wait, Request wait)
- Per-URL run results (success / failure / note) and a short log so you can
  resume an interrupted batch

This data never leaves your browser. There is no server, no analytics, no
telemetry, no third-party SDK, and no tracker bundled with this extension.

## What the extension does at runtime

When you click EXEC, the extension:

1. Reads the URLs you pasted from the popup.
2. Sends those URLs to a content script running inside the currently-open
   Google Search Console tab (`https://search.google.com/search-console/*`).
3. The content script types each URL into Search Console's own URL Inspection
   field and clicks the existing "Request Indexing" button, exactly as a human
   user would.

All HTTP traffic involved is between your browser and Google Search Console —
the same traffic that would happen if you used Search Console manually. The
extension itself makes no outbound network requests of its own.

## Permissions justification

- `storage` — save your URL list, timing settings, and per-run state locally
  so the popup can show progress and resume.
- `tabs` — locate the active Search Console tab so the content script can be
  injected into the correct page.
- `scripting` — inject the content script into the Search Console tab when the
  popup asks it to run.
- Host permission `https://search.google.com/*` — required because the
  extension's whole purpose is automating clicks on
  `search.google.com/search-console`.

The extension does not have access to any other site.

## Data we do not collect

- Personally identifiable information
- Authentication credentials
- Health, financial, or location data
- Browsing history outside of Search Console
- Anything you type on any non–Search Console page

## Contact

If you have privacy questions about this extension, please open an issue on the
repository or email the listed developer contact on the Chrome Web Store page.
