🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 🗺️ Maps

# 🗺️ Maps: the tables of `maps`

**Status:** ✅ specified

The 7 tables of the schema `maps`, with their columns, keys and indexes. The entities they hold are on
[Maps](../services/maps.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `maps.geocoded_place`

The position of an address, or the outline of an area, that a record holds: a customer's home, a site, a store, a stop, a plot, a delivery zone. Every address saved is geocoded on the company's own servers so that it can be shown on a map, used for travel times and searched by area (REQ-T13-02, REQ-T13-04).

- **Entities:** [E-T13-01](../../t13-maps-and-geodata/data/e-t13-01-geocoded-place.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** within an area, nearest to a point, within a travel time, outline (row-level security keeps PostgreSQL from using an index on a shape)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `record_type_id` | `uuid` | no | the id of [`config.record_type`](config.md#configrecord_type) |
| `record_id` | `uuid` | no | - |
| `address` | `text` | yes | 1 to 200 characters; may hold personal data |
| `normalised_address` | `text` | yes | 1 to 200 characters; from the source; may hold personal data |
| `shape` | `text` | no | one of `point`, `outline`; default `point`; valid geometry; may hold personal data |
| `position_latitude` | `numeric(9,6)` | yes | -90 to 90; WGS 84; may hold personal data |
| `position_longitude` | `numeric(9,6)` | yes | -180 to 180; WGS 84; may hold personal data |
| `precision` | `text` | no | one of `house`, `street`, `town`, `by-hand` |
| `confidence_percent` | `numeric(19,6)` | yes | - |
| `state` | `text` | no | one of `to-geocode`, `geocoded`, `not-found`; default `to-geocode` |
| `geocoded_at` | `timestamptz` | yes | - |
| `source_id` | `uuid` | yes | empty when a person placed it by hand |
| `outline` | `polygon` | yes | the points as longitude and latitude, closed and not self-crossing; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`maps.geodata_source`](#mapsgeodata_source) (`id`) | `source_id` | - |
| index, where `source_id is not null` | `source_id`, `id` | The geocoded place rows of one source, the newest first, and the deletion of that record |
| index | `precision`, `id` | The geocoded place rows filtered by precision, the newest first |
| index | `state`, `id` | The geocoded place rows filtered by state, the newest first |

### `maps.geodata_source`

One body of open geographic data the platform imports and serves from the company's own servers: map tiles, an address base for geocoding, a road graph for routing, parcels for plots. It records where the data comes from, its licence and attribution, its coverage and its version (REQ-T13-01 to REQ-T13-04).

- **Entities:** [E-T13-04](../../t13-maps-and-geodata/data/e-t13-04-geodata-source.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** hosting team

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `name` | `text` | no | 1 to 200 characters; unique |
| `kind` | `text` | no | one of `tiles`, `addresses`, `road-graph`, `parcels` |
| `coverage` | `text` | no | one of `countries`, `regions`; ISO 3166 |
| `origin_url` | `text` | no | 1 to 2,048 characters |
| `licence` | `text` | no | 1 to 200 characters; read before import |
| `attribution` | `text` | yes | 1 to 200 characters; shown on every map |
| `source_version` | `text` | no | 1 to 200 characters |
| `update_period_days` | `integer` | no | default `30` |
| `hosted` | `text` | no | one of `self-hosted`, `outside`; default `self-hosted`; outside if an administrator chose it |
| `state` | `text` | no | one of `importing`, `active`, `failed`, `outdated`, `retired`; default `importing` |
| `last_imported_on` | `date` | yes | - |
| `last_import_bytes` | `bigint` | yes | 0 or more |
| `last_import_seconds` | `integer` | yes | 0 or more |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name` | One geodata source by its name, and no second one with it |
| index | `kind`, `id` | The geodata source rows filtered by kind, the newest first |
| index | `coverage`, `id` | The geodata source rows filtered by coverage, the newest first |
| index | `state`, `id` | The geodata source rows filtered by state, the newest first |

### `maps.geodata_source_version`

One file of imported open geographic data (tiles, address base, road graph, parcels).

- **Entities:** [E-T13-04](../../t13-maps-and-geodata/data/e-t13-04-geodata-source.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** kind, coverage, state, hosting team

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `geodata_source_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `s3_url` | `text` | no | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; imported open geographic data (tiles, address base, road graph, parcels), in the bucket of the installation, never a company's. Never sent to a browser: the service checks the rights, then signs a short link |
| `file_size_bytes` | `bigint` | no | 0 or more |
| `file_sha256` | `text` | no | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`maps.geodata_source`](#mapsgeodata_source) (`id`), deleted with it | `geodata_source_id` | - |
| unique | `geodata_source_id`, `position` | The geodata source version rows of one geodata source, in order |

### `maps.map_layer`

One kind of thing a map or a plan shows, and how: the base map, the records of a type as points or areas, routes, live positions, or a floor or venue plan. Planning screens, the map layout of list views, mini-maps on record pages and area maps on dashboards are built from layers (decided by the owner on 2026-11-13, VD-18). Only roles with the map right see records on a map BR-F1-32.

- **Entities:** [E-T13-03](../../t13-maps-and-geodata/data/e-t13-03-map-layer.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** name

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `kind` | `text` | no | one of `base-map`, `records`, `areas`, `routes`, `live-positions`, `floor-or-venue-plan` |
| `record_type_id` | `uuid` | yes | the id of [`config.record_type`](config.md#configrecord_type) |
| `filter_id` | `uuid` | yes | the id of [`config.list_view`](config.md#configlist_view) |
| `shown_by_default` | `boolean` | no | default `true` |
| `right_needed` | `text` | no | one of `map-right`, `position-right`; default `map-right`; see below |
| `domain` | `text` | no | one of `field-and-mobility`, `land-and-property`, `sales-and-retail`, `floor-and-venue-plans` |
| `source` | `text` | no | one of `pack`, `company`; default `company` |
| `status` | `text` | no | one of `draft`, `published`, `retired`; default `draft` |
| `zoom_min` | `smallint` | yes | 0 to 24 |
| `zoom_max` | `smallint` | yes | 0 to 24 |
| `colour` | `text` | no | 1 to 32 characters |
| `icon` | `text` | yes | 1 to 64 characters |
| `clustering` | `boolean` | no | default `true` |
| `label_field` | `text` | yes | 1 to 255 characters |
| `geodata_source_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`maps.geodata_source`](#mapsgeodata_source) (`id`) | `geodata_source_id` | - |
| index, where `geodata_source_id is not null` | `geodata_source_id`, `id` | The map layer rows of one geodata source, the newest first, and the deletion of that record |
| index | `kind`, `id` | The map layer rows filtered by kind, the newest first |
| index, where `record_type_id is not null` | `record_type_id`, `id` | The map layer rows of one record type, the newest first |
| index | `domain`, `id` | The map layer rows filtered by domain, the newest first |

### `maps.map_layer_translation`

The texts of one map layer in one language.

- **Entities:** [E-T13-03](../../t13-maps-and-geodata/data/e-t13-03-map-layer.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `map_layer_id` | `uuid` | no | - |
| `language` | `text` | no | check `language ~ '^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$'`; proposed |
| `name` | `text` | no | 1 to 200 characters; unique per map; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`maps.map_layer`](#mapsmap_layer) (`id`), deleted with it | `map_layer_id` | - |
| unique | `map_layer_id`, `language` | One translation of one map layer, and no second one with the same language |
| unique | `name` | One map layer translation by its name, and no second one with it |

### `maps.route`

The way between ordered places for one profile of travel, with its distance, its time and its line on the map. The scheduling engine reads travel times to rank candidates and order rounds; the planning map draws the line (REQ-T13-03, REQ-T13-07).

- **Entities:** [E-T13-02](../../t13-maps-and-geodata/data/e-t13-02-route.md)
- **Kind:** `computed`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** the record it serves, not

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `computed_at` | `timestamptz` | no | default `now()`; when the row was last rebuilt; proposed |
| `for` | `text` | no | one of `round`, `assignment-proposal`, `trip` |
| `profile` | `text` | no | one of `car`, `van`, `truck`, `bicycle`, `foot`; default `car` |
| `distance_km` | `numeric(19,6)` | no | - |
| `travel_time_minutes` | `integer` | no | - |
| `state` | `text` | no | one of `computed`, `outdated`; default `computed` |
| `road_data_id` | `uuid` | no | - |
| `road_data_version` | `text` | no | 1 to 64 characters |
| `round_id` | `uuid` | yes | the id of [`hr.round`](hr.md#hrround) |
| `assignment_proposal_id` | `uuid` | yes | the id of [`hr.assignment_proposal`](hr.md#hrassignment_proposal) |
| `line` | `path` | yes | the points as longitude and latitude, in order; may hold personal data; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`maps.geodata_source`](#mapsgeodata_source) (`id`) | `road_data_id` | - |
| index | `road_data_id`, `id` | The route rows of one road data, the newest first, and the deletion of that record |

### `maps.route_stop`

One stop, in order, with the leg that leads to it.

- **Entities:** [E-T13-02](../../t13-maps-and-geodata/data/e-t13-02-route.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `route_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `place_id` | `uuid` | no | - |
| `leg_distance_km` | `numeric(19,6)` | yes | 0 or more |
| `leg_minutes` | `integer` | yes | 0 or more |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`maps.route`](#mapsroute) (`id`), deleted with it | `route_id` | - |
| foreign key to [`maps.geocoded_place`](#mapsgeocoded_place) (`id`) | `place_id` | - |
| unique | `route_id`, `position` | The route stop rows of one route, in order |
| index | `place_id`, `id` | The route stop rows of one place, the newest first, and the deletion of that record |

---

⬅️ [Manufacturing](manufacturing.md) · ⬆️ [Up](README.md) · ➡️ [Marketing](marketing.md)
