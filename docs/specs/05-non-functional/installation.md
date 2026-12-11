🏠 [Specs](../README.md) › 📏 [Non-functional requirements](README.md) › 📦 Installation

# 📦 Installation

**Status:** ✅ specified

## Requirement

- **One company:** one Docker Compose command on a single server.
- **An IT provider:** a Helm chart on Kubernetes, hosting many companies.
- Both use the same images. See [D18](../06-decisions/foundations/d18-installation.md).

**Server:**

- The ERP, with small local AI models, runs on an ordinary server with no graphics card, for example 8 processor
  cores and 32 GB of memory. Its AI is then slower and simpler.
- A graphics card, or an external provider (D5), gives better AI.
- **The ERP works fully with the AI turned off**. See [D22](../06-decisions/foundations/d22-no-graphics-card-needed.md).

**Laptop profile** (D408): the whole stack within 8 GB of RAM on a laptop, to be proved by a measured prototype on the
owner's machine before it is promised (REQ-T09-03); the server example above stays the comfortable size. With the AI
turned off, Milvus is not installed (REQ-T08-01), which frees 2 to 4 GB.

## Measures

- **One command:** `docker compose --profile server up` starts one company on one server, from the single file
  `infra/compose/compose.yaml`
  ([D595](../06-decisions/technical/d595-everything-runs-locally-from-one-compose-file.md)); no other Compose file
  exists.
- **Profiles switch the configuration:** `server`, `laptop`, `devops`, `e2e`, and `ai` added to `server` or `laptop`.
  Without a profile, Compose starts nothing.
- **Every image has a healthcheck**, and the installer checks the machine before it starts
  ([REQ-T09-03](../03-technical/t09-install-backups-and-updates/requirements/req-t09-03-laptop-profile.md)).
- **Helm** for an IT provider's Kubernetes, from the same images
  ([REQ-T09-02](../03-technical/t09-install-backups-and-updates/requirements/req-t09-02-compose-and-helm.md)).
- **Files:** every installation has an S3 server, the laptop included, where it is **Garage**; no file is kept on the
  disk of a service
  ([D597](../06-decisions/technical/d597-files-in-the-company-s-s3-bucket.md)).
- **The virus scan** of every file needs 1 to 2 GB of memory on the server, so the laptop profile may turn it off
  ([D597](../06-decisions/technical/d597-files-in-the-company-s-s3-bucket.md)).
- **The laptop profile** stays within 8 GB of RAM once measured; the AI turned off frees 2 to 4 GB.
- **Checked by:** Playwright runs against the real images started by the `e2e` profile, and a plan that changes an image
  also changes the Compose file (D595, TKT-34).

## Open questions

- The 8 GB budget of the laptop profile is not promised until a measured prototype proves it
  ([REQ-T09-03](../03-technical/t09-install-backups-and-updates/requirements/req-t09-03-laptop-profile.md), D408).

---

⬅️ [Updates](updates.md) · ⬆️ [Up](README.md) · ➡️ [Data isolation](data-isolation.md)
