# pangurlabs-website

Source for the Pangur Labs LLC website, served by Firebase Hosting (Google Cloud, project `ms-shared-website`) at
[pangurlabs.com](https://pangurlabs.com).

Plain static HTML and CSS: no framework, no build step. The only script is the demo form's (`matterseal/demo.html`).

## Files

| File           | Purpose                                                   |
| -------------- | --------------------------------------------------------- |
| `index.html`   | Landing page: the same page as `matterseal/index.html`, written from it by `python3 scripts/sync-home.py` (edit the MatterSeal page, then run the script) |
| `support.html` | Support contact and FAQ                                   |
| `privacy.html` | Privacy policy (MatterSeal; linked from every page)      |
| `privacy-apple.html` | Privacy policy for the App Store apps (DockStick), unlinked |
| `matterseal/index.html` | MatterSeal product page (also the home page Google's app review reads); its own stylesheet `matterseal/site.css`, app pictures in `matterseal/img/app/` (light and dark) |
| `matterseal/privacy.html` | Hosted MatterSeal privacy policy (the Google sign-in app links here) |
| `matterseal/terms.html` | Hosted MatterSeal terms of service |
| `matterseal/data-processing.html` | Hosted MatterSeal data processing agreement |
| `matterseal/subprocessors.html` | Hosted MatterSeal subprocessor list |
| `matterseal/demo.html` | The "Ask for a demo" form. Its script gets a token and a small proof of work from the demo request service (Cloud Run in `ms-shared-website`, `engine-go/cmd/demo-request` in PangurLabs/matterseal) through the rewrites in `firebase.json`, then posts the request there; the owner reads it in the admin console's Demo requests tab. The one place this site runs script of its own |
| `matterseal/setup.html` | Points firms that run their own server to the setup steps, which sit behind sign-in on the customer portal (account.matterseal.com/setup), never on this public site |
| `matterseal/quickbooks-disconnected.html` | Where Intuit sends someone who disconnects MatterSeal from inside QuickBooks (the Disconnect URL on our Intuit app); not linked or indexed |
| `style.css`    | Shared stylesheet, with automatic dark mode               |
| `.nojekyll`    | Tells GitHub Pages to serve files as-is, without Jekyll   |

The `CNAME` file is left over from GitHub Pages and is not served.

## Deploying

A pull request gets an unlisted preview link (`.github/workflows/publish.yml`, no key file: Google trusts
that workflow by repository number). Merging to `main` publishes the live site; the `publish` workflow can also be
run by hand on `main`. `index.html` is a copy of `matterseal/index.html` made by `python3 scripts/sync-home.py`: edit that page, run
the script and commit both, or the pull request's check fails. `firebase.json` says what is served. After changing a page's own script, run `python3 scripts/headers.py --write`: the
Content-Security-Policy in `firebase.json` names each inline script by its hash, and the publish job stops when they differ.
`scripts/verify-hosting.sh <url>` compares every served file with the checkout.

The `matterseal/` pages are generated from the drafts in the project's legal folder
(`legal/hosted/build-pages.py`, which holds the product name in one place). Edit the drafts and
regenerate rather than editing the HTML by hand.
