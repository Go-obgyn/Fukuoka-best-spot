# Assumptions

## Upstream design source
- `design.md` was initialized on 2026-04-17 via `npx getdesign@latest add airbnb`.
- Reference sources:
  - https://github.com/VoltAgent/awesome-design-md/tree/main/design-md/airbnb
  - https://getdesign.md/airbnb/design-md
- The generated local file is the canonical source for this repository from this point forward.
- The upstream preview HTML was also inspected to confirm color, typography, spacing, radius, and component cues because the generated markdown includes some character-encoding noise in a few spots.

## Project assumptions
- Authentication is scaffolded for admin ownership, but the MVP can treat a single local admin user as the primary content editor.
- Image storage uses the local filesystem during development through an abstraction that can later switch to object storage without changing route handlers.
- Map display uses Leaflet with OpenStreetMap tiles in development.
- Seeds provide enough data to exercise list, filter, detail, and edit flows locally without external services.
- Public/non-public visibility is controlled at the spot level in MVP. Draft editing history is out of scope.
- The first implementation optimizes for reproducible local development, then for future deployment hardening.
