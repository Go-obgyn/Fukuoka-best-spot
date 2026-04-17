## Project
This repository builds a Fukuoka tourism website centered on Fukuoka City.
The product should let users browse, view details, register, and edit sightseeing spots with images.

## Primary goals
1. Clear information architecture
2. Mobile-first usability
3. Reproducible team development workflow
4. Consistent UI driven by design.md
5. Beginner-friendly code organization

## Required reading order
Before making changes, read these files in order:
1. design.md
2. README.md
3. docs/architecture.md
4. docs/data-model.md
5. docs/development-workflow.md
6. docs/frontend-plan.md
7. docs/ux-plan.md

## Technical stack
- Backend: Flask
- Template engine: Jinja
- CSS framework: Bootstrap 5
- Database: PostgreSQL
- ORM: Flask-SQLAlchemy
- Migration: Flask-Migrate
- Forms: Flask-WTF
- Map: Leaflet
- Tests: pytest

## Architecture rules
- Use Flask app factory
- Use blueprints for feature separation
- Keep config, routes, forms, models, and templates separated by responsibility
- Keep migrations in version control
- Keep seed scripts separate from migrations
- Prefer simple server-rendered pages over early SPA complexity

## Repository rules
Commit:
- application code
- templates
- static assets required for source control
- migrations
- seed scripts
- docs
- requirements.txt
- compose.yaml
- .env.example

Do not commit:
- .env
- database files
- runtime upload files
- secrets
- API keys
- local cache files

## Team workflow rules
- Do not push directly to main
- Use feature branches
- Use pull requests
- If schema changes, include migration files in the same PR
- Update docs when architecture or workflow changes
- Keep PRs reasonably small and reviewable

## UX rules
- Mobile-first
- Users should understand what each spot is at a glance
- Photo-led cards, but text hierarchy must stay clear
- Filtering should be visible and easy to use
- Forms should be easy to scan and complete on mobile
- Prefer spacing, hierarchy, and consistency over visual noise
- Use design.md as the design source of truth

## Content and domain rules
- Focus on Fukuoka City first
- Required spot data:
  - name
  - description
  - address
  - area
  - category
  - latitude
  - longitude
- Optional spot data:
  - official_url
  - business_hours
  - image alt text
- Support multiple images per spot
- Track published / unpublished state

## Database rules
- Use PostgreSQL for development and team collaboration
- Never use a shared SQLite file through Git
- Reproduce schema with migrations
- Reproduce initial data with seed scripts
- Document local DB and shared staging DB roles separately

## UI implementation rules
- Follow design.md strictly
- Bootstrap is the base layer
- Add custom CSS only when Bootstrap alone is insufficient
- Avoid ad hoc styling inside templates unless truly local
- Keep reusable components visually consistent

## Documentation rules
A task is not complete unless:
- code is updated
- docs are updated if needed
- migrations are included when schema changed
- seed changes are documented
- manual verification steps or tests are added

## Review checklist
Before finishing work, verify:
- app runs locally
- migrations apply cleanly
- seed scripts run
- list/detail/create/edit flows work
- image upload works
- map renders on detail page
- README setup steps are accurate
- design.md and implementation are aligned

## Preferred work sequence
1. confirm current repository state
2. confirm design.md
3. plan architecture
4. implement models and migrations
5. implement seed scripts
6. implement list/detail pages
7. implement create/edit forms
8. implement image upload
9. implement map view
10. update docs
11. run tests and final review
