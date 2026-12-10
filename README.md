# FastAPI Base

A Kelor Project Base for a full-stack app: the official [Full Stack FastAPI Template](https://github.com/fastapi/full-stack-fastapi-template), with a FastAPI backend in `backend/` and a React frontend in `frontend/`.

## Placeholders

Blocks can add code at these standard placeholders. Each one has an end line right below it, with `:end` after its name (`// kelor:imports:end`): Kelor writes the Blocks' code between the two lines and keeps everything else in the file as it is.

| File | Placeholder | For |
| --- | --- | --- |
| `backend/app/main.py` | `# kelor:imports` | imports for the backend's main module |
| `backend/app/main.py` | `# kelor:middleware` | `app.add_middleware(...)` calls; they run inside CORS, so CORS headers reach every response |
| `backend/app/main.py` | `# kelor:routes` | routers, included after the API router |
| `backend/app/alembic/env.py` | `# kelor:imports` | imports of a Block's SQLModel tables, so Alembic's autogenerate sees them |
| `compose.yml` | `# kelor:env` | environment variables of the `backend` service |
| `compose.yml` | `# kelor:services` | services, such as Redis |
| `compose.yml` | `# kelor:volumes` | named volumes for those services |
| `compose.override.yml` | `# kelor:services` | development settings for those services, such as ports |
| `compose.deploy.yml` | `# kelor:services` | deployment settings for those services |
| `frontend/src/main.tsx` | `// kelor:imports` | imports for the frontend's entry point |
| `frontend/src/main.tsx` | `{/* kelor:providers */}` | app-wide components, next to the `<Toaster>` |
| `frontend/src/providers.tsx` | `// kelor:imports` | imports for the provider list |
| `frontend/src/providers.tsx` | `// kelor:wrappers` | providers that wrap the app's pages, one entry each, such as `SessionProvider,` |

Blocks add Python packages to `backend/pyproject.toml` and npm packages to `frontend/package.json` with their `packages` key.

## Changes from the template

- The placeholders above.
- `frontend/src/providers.tsx`, which nests the providers in its list around the app's pages; `frontend/src/main.tsx` renders `<Providers>` around `<RouterProvider>`, the `<Toaster>` and `{/* kelor:providers */}`, inside the template's own theme and query providers. Providers listed first wrap the others.
- Routes without tags get their own name as their OpenAPI operation ID; the template crashed at import on such a route.
- The template's own Sentry setup (`SENTRY_DSN`, the `sentry-sdk` package and its `init` call) is removed: error tracking is a Block's job.
- The template's symbolic links under `.agents/skills/` and `.claude/skills/` are removed, because Kelor rejects symbolic links.
- The template's own repository-maintenance workflows (issue and release automation) are removed; its test and deployment workflows are kept.
- This root `README.md` replaces the template's, because Kelor leaves it out of projects. The template's documentation for projects is in `development.md`, `deployment.md`, `backend/README.md` and `frontend/README.md`.

## Use it

Generate a project from this Base in Kelor's Builder, then follow `development.md`.

## Licence

The template is by Sebastián Ramírez and is under the MIT licence; see [LICENSE](LICENSE).
