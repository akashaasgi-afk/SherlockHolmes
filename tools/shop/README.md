# The music shop (31 December 2026)
Prices of the Architect: $1.50 a song, $15 a year, taxes included. Pages: radio/shop.html and radio/licence.html. Server: `worker-module.js`, a part of the LIVE Worker sherlockholmes (route /shop/, before `export`). Orders: table music_orders (no names, no emails).
- It sells ONLY through Stripe Managed Payments (Stripe is the seller of record and pays VAT). Until the Architect switches it on at https://dashboard.stripe.com/settings/managed-payments, the page says "Opening soon"; within 10 minutes after that it opens by itself.
- Full refund within 14 days, so no waiver of rights is needed (Lilith, 31 December). A refund in Stripe closes the download.
- Songs of listeners (`guest`) are never sold. The files are the same MP3 as on air (128 kbit/s) and we say so. UPGRADE: keep a 320 kbit/s or WAV master of every new song in a private place and sell that.
- Businesses: written licence only, not sold here.

## The door (31 December 2026)
The shop sells only when `shop_settings.open` is true in Supabase AND Stripe Managed Payments is on.
It was open for a few minutes on 31 December and then closed again. Open it after both are done:
1. the producer has signed the transfer of rights to the company;
2. the Wyoming filing number of the company stands on `radio/licence.html`.
`update shop_settings set open=true, why='…', updated_at=now() where id=1;`
