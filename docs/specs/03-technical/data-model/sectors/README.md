🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ Tables by sector

# 🗃️ Tables by sector

**Status:** ✅ specified

Every entity of the sectors. A sector adds two things to a company's database:

- **Its own tables**, in its own schema (`sc01`), created by the configuration service when the company activates it. A
  company that does not use a sector holds none of its tables.
- **Fields on a table that exists already**, for an entity of kind `same`. They are custom fields with a typed
  definition ([TC-03](../../challenges/tc-03-no-code-configuration-and-schema.md)), shipped with the sector pack: a
  construction site is a project with more fields.

The columns are those of [Tables by service](../services/README.md#how-to-read-a-page).

## Contents

| | Sector |
|---|---|
| 🏗️ | [SC01 Construction](sc01.md) |
| 🛍️ | [SC02 Retail](sc02.md) |
| 💼 | [SC03 Services](sc03.md) |
| 🏠 | [SC04 Home care](sc04.md) |
| 🏭 | [SC05 Manufacturing](sc05.md) |
| 🍽️ | [SC06 Restaurant and hospitality](sc06.md) |
| 🚛 | [SC07 Transport and logistics](sc07.md) |
| 🤲 | [SC08 Non-profit association](sc08.md) |
| 🩺 | [SC09 Health practices](sc09.md) |
| 🏘️ | [SC10 Real estate](sc10.md) |
| ⚖️ | [SC11 Professional firms](sc11.md) |
| 🎓 | [SC12 Education and training](sc12.md) |
| 🌾 | [SC13 Agriculture and food](sc13.md) |
| 💻 | [SC14 IT and software](sc14.md) |
| 📦 | [SC15 Wholesale and distribution](sc15.md) |
| 🎭 | [SC16 Events and culture](sc16.md) |
| 💇 | [SC17 Beauty and wellness](sc17.md) |
| 🏋️ | [SC18 Sports and fitness](sc18.md) |
| 🔧 | [SC19 Trades and home services](sc19.md) |
| 🏛️ | [SC20 Public bodies](sc20.md) |

---

⬅️ [Tables by service](../services/README.md) · ⬆️ [Up](../README.md) · ➡️ [The tables, schema by schema](../tables/README.md)
