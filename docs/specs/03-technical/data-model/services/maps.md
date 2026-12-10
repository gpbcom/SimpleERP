🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 🗺️ Maps

# 🗺️ Maps

**Status:** ✅ specified

Places, layers and routes. Schema `maps`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-T13-01 Geocoded place](../../t13-maps-and-geodata/data/e-t13-01-geocoded-place.md) | `geocoded_place` | record | company | - | `geodata_source` | Pins can be moved by hand, so not computed |
| [E-T13-02 Route](../../t13-maps-and-geodata/data/e-t13-02-route.md) | `route` | computed | company | - | `geodata_source`, `geocoded_place`, `hr.round`, `hr.assignment_proposal` | Also serves a trip ([E-SC07-02](../../../08-sectors/sc07-transport/data/e-sc07-02-trip.md)) |
| [E-T13-03 Map layer](../../t13-maps-and-geodata/data/e-t13-03-map-layer.md) | `map_layer` | record | company | - | `config.record_type`, `config.list_view`, `geodata_source` | - |
| [E-T13-04 Geodata source](../../t13-maps-and-geodata/data/e-t13-04-geodata-source.md) | `geodata_source` | record | company | - | - | Imported data sits in object storage |

---

⬅️ [Manufacturing](manufacturing.md) · ⬆️ [Up](README.md) · ➡️ [Marketing](marketing.md)
