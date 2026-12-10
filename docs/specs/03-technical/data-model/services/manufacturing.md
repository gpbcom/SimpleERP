🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 🏭 Manufacturing

# 🏭 Manufacturing

**Status:** ✅ specified

Bills of materials, work orders and quality. Schema `manufacturing`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F12-01 Bill of materials](../../../02-functional/f12-manufacturing/data/e-f12-01-bill-of-materials.md) | `bill_of_materials` | record | company | - | `stock.item` | - |
| [E-F12-02 Work centre](../../../02-functional/f12-manufacturing/data/e-f12-02-work-centre.md) | `work_centre` | record | company | - | `platform.company_site` | - |
| [E-F12-03 Routing operation](../../../02-functional/f12-manufacturing/data/e-f12-03-routing-operation.md) | `routing_operation` | record | company | - | `work_centre` | Routing itself has no page: sequence and product are columns |
| [E-F12-04 Manufacturing order](../../../02-functional/f12-manufacturing/data/e-f12-04-manufacturing-order.md) | `manufacturing_order` | record | company | - | `stock.item`, `bill_of_materials`, `stock.lot`, `sales.customer`, `sales.invoice` | Also unbuild, rework and repair orders (D573) |
| [E-F12-05 Work order](../../../02-functional/f12-manufacturing/data/e-f12-05-work-order.md) | `work_order` | line | company | `manufacturing_order` | `routing_operation`, `hr.employee` | - |
| [E-F12-06 Component consumption](../../../02-functional/f12-manufacturing/data/e-f12-06-component-consumption.md) | `component_consumption` | entry | company | - | `manufacturing_order`, `stock.item`, `stock.lot` | - |
| [E-F12-07 Quality control point](../../../02-functional/f12-manufacturing/data/e-f12-07-quality-control-point.md) | `quality_control_point` | record | company | - | `routing_operation` | - |
| [E-F12-08 Non-conformity](../../../02-functional/f12-manufacturing/data/e-f12-08-non-conformity.md) | `non_conformity` | record | company | - | `manufacturing_order`, `stock.lot` | - |
| [E-F12-09 Equipment](../../../02-functional/f12-manufacturing/data/e-f12-09-equipment.md) | `equipment` | record | company | - | `work_centre` | Overlaps [E-F12-33](../../../02-functional/f12-manufacturing/data/e-f12-33-tool.md) Tool, kept apart: tool has a life count |
| [E-F12-10 Maintenance request](../../../02-functional/f12-manufacturing/data/e-f12-10-maintenance-request.md) | `maintenance_request` | record | company | - | `equipment` | - |
| [E-F12-11 Engineering change](../../../02-functional/f12-manufacturing/data/e-f12-11-engineering-change.md) | `engineering_change` | record | company | - | `stock.item`, `bill_of_materials`, `routing_operation` | - |
| [E-F12-12 Master plan line](../../../02-functional/f12-manufacturing/data/e-f12-12-master-plan-line.md) | `master_plan_line` | record | company | - | `stock.item` | - |
| [E-F12-13 Machine signal](../../../02-functional/f12-manufacturing/data/e-f12-13-machine-signal.md) | `machine_signal` | entry | company | - | `work_centre` | - |
| [E-F12-14 Product compliance file](../../../02-functional/f12-manufacturing/data/e-f12-14-product-compliance-file.md) | `product_compliance_file` | record | company | - | `stock.item` | - |
| [E-F12-15 Waste register line](../../../02-functional/f12-manufacturing/data/e-f12-15-waste-register-line.md) | `waste_register_line` | entry | company | - | `platform.company_site` | - |
| [E-F12-16 Calibration](../../../02-functional/f12-manufacturing/data/e-f12-16-calibration.md) | `calibration` | record | company | - | `equipment` | - |
| [E-F12-17 Qualification requirement](../../../02-functional/f12-manufacturing/data/e-f12-17-qualification-requirement.md) | `qualification_requirement` | line | company | `work_centre` | `hr.qualification_type` | Page cites [E-F9-12](../../../02-functional/f09-hr-and-projects/data/e-f09-12-certification.md) (held), but a requirement names a type |
| [E-F12-18 Schedule slot](../../../02-functional/f12-manufacturing/data/e-f12-18-schedule-slot.md) | `schedule_slot` | record | company | - | `work_order`, `work_centre` | - |
| [E-F12-19 FMEA line](../../../02-functional/f12-manufacturing/data/e-f12-19-fmea-line.md) | `fmea_line` | record | company | - | `bill_of_materials`, `routing_operation` | - |
| [E-F12-20 Control chart](../../../02-functional/f12-manufacturing/data/e-f12-20-control-chart.md) | `control_chart` | computed | company | - | `quality_control_point` | - |
| [E-F12-21 Work-in-progress valuation](../../../02-functional/f12-manufacturing/data/e-f12-21-work-in-progress-valuation.md) | `wip_valuation` | document | company | - | `accounting.journal_entry` | Posts a journal entry to accounting |
| [E-F12-22 Work instruction version](../../../02-functional/f12-manufacturing/data/e-f12-22-work-instruction-version.md) | `work_instruction_version` | line | company | `routing_operation` | - | Acknowledgements are child rows |
| [E-F12-23 Energy reading](../../../02-functional/f12-manufacturing/data/e-f12-23-energy-reading.md) | `energy_reading` | entry | company | - | `work_centre` | - |
| [E-F12-24 Product passport](../../../02-functional/f12-manufacturing/data/e-f12-24-product-passport.md) | `product_passport` | document | company | - | `stock.item`, `product_compliance_file` | Each version kept |
| [E-F12-25 Recipe](../../../02-functional/f12-manufacturing/data/e-f12-25-recipe.md) | `recipe` | record | company | - | `stock.item` | Also the SC06 hospitality recipe (merged, D517) |
| [E-F12-27 Safety register](../../../02-functional/f12-manufacturing/data/e-f12-27-safety-register.md) | `safety_register` | record | company | - | `platform.company_site`, `equipment` | Checks are child rows |
| [E-F12-28 Shop-floor terminal](../../../02-functional/f12-manufacturing/data/e-f12-28-shop-floor-terminal.md) | `shop_floor_terminal` | record | company | - | `work_centre`, `work_order`, `hr.employee` | - |
| [E-F12-29 Unbuild order](../../../02-functional/f12-manufacturing/data/e-f12-29-unbuild-order.md) | `manufacturing.manufacturing_order` | same | company | - | - | Page says it is not a separate entity (D573) |
| [E-F12-30 CAD document](../../../02-functional/f12-manufacturing/data/e-f12-30-cad-document.md) | `cad_document` | record | company | - | `stock.item`, `bill_of_materials`, `routing_operation`, `engineering_change` | File itself is in the file store; row holds the link |
| [E-F12-31 Kanban card](../../../02-functional/f12-manufacturing/data/e-f12-31-kanban-card.md) | `kanban_card` | record | company | - | `stock.item`, `stock.location`, `stock.reordering_rule`, `manufacturing_order` | - |
| [E-F12-32 MPS line](../../../02-functional/f12-manufacturing/data/e-f12-32-mps-line.md) | `mps_line` | record | company | - | `master_plan_line`, `stock.item` | One per product and week, with its own states |
| [E-F12-33 Tool](../../../02-functional/f12-manufacturing/data/e-f12-33-tool.md) | `tool` | record | company | - | `work_centre` | - |

---

⬅️ [Legal](legal.md) · ⬆️ [Up](README.md) · ➡️ [Maps](maps.md)
