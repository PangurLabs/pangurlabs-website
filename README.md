# pangurlabs.github.io

Source for the Pangur Labs LLC website, served by GitHub Pages at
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
| `style.css`    | Shared stylesheet, with automatic dark mode               |
| `.nojekyll`    | Tells GitHub Pages to serve files as-is, without Jekyll   |

The `CNAME` file is managed by GitHub when the custom domain is set in the
repository's Pages settings.

## Deploying

Pushes to `main` deploy automatically.

The `matterseal/` pages are generated from the drafts in the project's legal folder
(`legal/hosted/build-pages.py`, which holds the product name in one place). Edit the drafts and
regenerate rather than editing the HTML by hand.
