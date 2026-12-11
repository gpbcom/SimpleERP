🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 📥 Purchasing

# 📥 Purchasing

**Status:** ✅ specified

Suppliers, purchase orders and their invoices. Schema `purchasing`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F7-01 Supplier record](../../../02-functional/f07-purchasing-and-stock/data/e-f07-01-supplier-record.md) | `supplier` | record | company | - | - | - |
| [E-F7-02 Purchase request](../../../02-functional/f07-purchasing-and-stock/data/e-f07-02-purchase-request.md) | `purchase_request` | record | company | - | `supplier`, `stock.item`, `projects.project`, `hr.department` | Project or department is one or the other. Lines are child rows |
| [E-F7-03 Purchase order](../../../02-functional/f07-purchasing-and-stock/data/e-f07-03-purchase-order.md) | `purchase_order` | document | company | - | `supplier`, `purchase_request`, `supplier_contract`, `stock.item` | Frozen once sent. Contract holds the prices it takes. Lines are child rows; number per year, gaps allowed |
| [E-F7-05 Supplier invoice](../../../02-functional/f07-purchasing-and-stock/data/e-f07-05-supplier-invoice.md) | `supplier_invoice` | document | company | - | `supplier`, `purchase_order`, `stock.transfer` | Frozen once sent to accounting. Lines are child rows |
| [E-F7-13 Call for tenders](../../../02-functional/f07-purchasing-and-stock/data/e-f07-13-call-for-tenders.md) | `call_for_tenders` | record | company | - | `purchase_request`, `supplier` | Winner and answers hold suppliers. Quotes are child rows |
| [E-F7-15 Supplier contract](../../../02-functional/f07-purchasing-and-stock/data/e-f07-15-supplier-contract.md) | `supplier_contract` | record | company | - | `supplier`, `stock.item` | - |
| [E-F7-16 Supplier score](../../../02-functional/f07-purchasing-and-stock/data/e-f07-16-supplier-score.md) | `supplier_score` | computed | company | - | `supplier` | From receipts, quality checks and supplier invoices |
| [E-F7-17 Approved catalogue](../../../02-functional/f07-purchasing-and-stock/data/e-f07-17-approved-catalogue.md) | `approved_catalogue` | record | company | - | `supplier`, `supplier_contract` | Carts become purchase requests, which hold nothing back |
| [E-F7-26 EDI message](../../../02-functional/f07-purchasing-and-stock/data/e-f07-26-edi-message.md) | `edi_message` | record | company | - | `supplier`, `purchase_order`, `supplier_invoice` | Resent after correction, so not an entry |

---

⬅️ [Projects](projects.md) · ⬆️ [Up](README.md) · ➡️ [RAG](rag.md)
