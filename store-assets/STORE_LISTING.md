# Chrome Web Store Listing — Fill-in Sheet

Copy each section into the matching field in Chrome Web Store Developer
Dashboard.

---

## Name (≤ 75 chars)

```
Bulk Request Indexing for Search Console
```

## Short description (≤ 132 chars)

```
Paste URLs or a sitemap, then auto-click Request Indexing in Search Console for each one — local, no server, resumable.
```

## Detailed description (≤ 16,000 chars)

```
Tired of clicking "Request Indexing" hundreds of times after a content
refresh? This extension automates that exact button — and nothing else.

WHAT IT DOES
1. Paste a flat URL list OR an entire sitemap.xml into the popup.
2. Open your Google Search Console property's URL Inspection page.
3. Click EXEC. The extension types each URL into Search Console's own input,
   waits for the inspection result, clicks the existing "Request Indexing"
   button, dismisses the confirmation dialog, and moves on to the next URL.

INTENDED USERS
- Site owners and SEO practitioners who manage their own properties in
  Google Search Console.
- Anyone refreshing many pages at once after a relaunch, migration, or bulk
  content update.

WHAT IT DOES NOT DO
- It does NOT bypass Google's daily indexing quota. When the quota dialog
  appears, the queue stops and reports it.
- It does NOT submit URLs to any third-party service.
- It does NOT send your URL list anywhere — everything stays in your browser.

PRIVACY
- No analytics, no telemetry, no remote servers.
- The only host permission is search.google.com — that's the page being
  automated. No other site is touched.
- Your URL list and run state are stored only in chrome.storage.local.

FEATURES
- Sitemap.xml paste: just dump the whole XML, URLs are auto-extracted.
- Adjustable timing: inspect-wait and request-wait seconds, so you can match
  Search Console's loading speed on your account.
- Resume: if you stop or close the popup mid-run, successful URLs are
  remembered and skipped on next start.
- Quota-aware: detects the "daily quota exceeded" dialog and stops the queue.
- Multi-language UI matchers: works on English and Chinese Search Console.

USAGE
1. Pin the extension.
2. Open https://search.google.com/search-console and pick your property.
3. Click the extension icon, paste URLs (or a sitemap), pick wait times.
4. Click EXEC.

TROUBLESHOOTING
- If the popup says "Switch to a Search Console tab first," make sure the
  active tab is on search.google.com/search-console.
- If the Request Indexing button isn't found, click PROBE to dump nearby
  clickable elements to the log — usually Search Console is still loading or
  the property isn't selected yet.
- This tool clicks Search Console's own button. The actual indexing decision,
  delay, and quota are entirely in Google's hands.

This extension is not affiliated with Google.
```

## Category

```
Developer Tools
```

## Language

```
English (United States)
```

---

## Permissions justification (required during review)

Paste these verbatim into the "Permission justifications" section.

### storage
> Saves the user's URL list, the two timing settings, and the per-URL run
> state (success / failure / log) so the popup can show progress and resume
> after an interruption. Local-only via chrome.storage.local — never sent
> off-device.

### tabs
> Used to locate the user's currently active Google Search Console tab so the
> content script can be injected into the correct page. The extension reads
> only the active tab's URL to verify it is on search.google.com — it does
> not enumerate or read other tabs' content.

### scripting
> Used to inject the content script into the active Search Console tab when
> the user presses EXEC or PROBE. The script automates clicks on Search
> Console's own URL Inspection / Request Indexing UI.

### Host permission: https://search.google.com/*
> The extension's only function is automating the Request Indexing button on
> Google Search Console. The host permission is scoped to that single domain.

### Remote code
> The extension does not load, execute, or evaluate any remote code. All
> scripts, fonts, and assets are bundled in the package.

### Single purpose
> Automate Google Search Console's Request Indexing button for a
> user-supplied list of URLs.

---

## Privacy practices form answers

- Personally identifiable info: NO
- Health info: NO
- Financial / payment info: NO
- Authentication info: NO
- Personal communications: NO
- Location: NO
- Web history: NO
- User activity (clicks, keystrokes, etc.): NO
- Website content (text, images, etc.): NO

Certifications to check:
- [x] I do not sell or transfer user data to third parties, outside of
      the approved use cases.
- [x] I do not use or transfer user data for purposes that are unrelated
      to my item's single purpose.
- [x] I do not use or transfer user data to determine creditworthiness or
      for lending purposes.

Privacy policy URL: _host PRIVACY.md somewhere public (GitHub README, your
own site, GitHub Pages, gist, etc.) and paste the URL here._

---

## Support contact

Use the same email you registered the developer account with, or a public
GitHub issues URL.
