# Peachy Pennies website

The static pages behind the links in the app (Settings › About) and in App Store Connect.

| Page | Path |
| --- | --- |
| Home | /peachypennies/ |
| Privacy policy | /peachypennies/privacy/ |
| Support | /peachypennies/support/ |

The pages are built from `website-build.py`. Edit the text there and run it again, rather than editing the HTML by hand.

## Publishing with GitHub Pages

Pages is turned on for this repository (**Settings › Pages**, deploying from the `main` branch, `/ (root)`). Without a custom domain the pages are at:

- https://elmore87.github.io/peachy-pennies-/peachypennies/privacy/
- https://elmore87.github.io/peachy-pennies-/peachypennies/support/

All links in the pages are relative, so the same files work with or without a custom domain.

## Using elmore87.co.uk

The app links to `https://elmore87.co.uk/peachypennies/privacy` and `/support`. To serve the site there:

1. At your domain registrar, add four `A` records for `elmore87.co.uk` (host `@`):
   `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`.
   Add a `CNAME` record for `www` pointing to `elmore87.github.io`.
   Leave the MX (email) records alone.
2. In **Settings › Pages › Custom domain**, enter `elmore87.co.uk` and save. Once the DNS check passes, tick **Enforce HTTPS**.
3. Optional but recommended: verify the domain under your GitHub account's **Settings › Pages** so nobody else can claim it.

DNS changes can take from a few minutes to a day to take effect.
