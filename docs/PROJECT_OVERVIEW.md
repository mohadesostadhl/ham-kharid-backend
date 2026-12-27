# Hamkharid — B2C festival marketplace

Brands offer limited stock at a fixed festival price; individual consumers reserve
small quantities. New B2C festivals convert positive active purchases to orders
after the deadline, without a collective minimum. The owner can finalize an expired
festival through the dashboard; the deadline command is an optional alternative.
Legacy collective campaigns retain their threshold behavior through sale_mode.

The Persian web application supports buyers and sellers. Buyers discover campaigns,
reserve within limits, cancel before the deadline, and follow orders. Sellers create
products, publish campaigns, and record shipment and delivery.

This is an academic MVP with fictional demonstration data and a simulated wallet.
It does not collect real payments, shipping addresses, or real fulfillment commitments.
Real payment and shipping coordination
are explicitly outside the application. Product illustrations are original SVG artwork,
not photographs of actual goods.

## Repository map

- `backend/`: independent Git repository; Django/DRF API, PostgreSQL, migrations, tests,
  management commands, and these shared technical documents.
- `frontend/`: independent Git repository; Nuxt/Vue/TypeScript application and integration tests.
- PostgreSQL is used by the hosted backend; SQLite is the local development fallback.

Both repositories are on GitHub and deploy to Vercel on push. Public frontend:
https://ham-kharid-frontend.vercel.app/ ; backend:
https://ham-kharid-backend.vercel.app/ . The evidence matrix is at `/delivery`.

## Presentation path

Read FINAL_DELIVERY and the frontend CHECKOUT_GUIDE. The hosted catalog has five
explicitly fictional festivals; local seed_demo also includes legacy states.
Live browser checks cover seller/admin access and buyer credit through recorded shipment.
