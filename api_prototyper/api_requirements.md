# API Requirements – Inventory API

## Domain Overview
The API tracks products and stock levels for an online store. Staff can record inventory changes, and analysts can identify products that need restocking.

## Target Users
- Inventory staff: create and update products, record stock changes, and review stock history.
- Analysts: view inventory and generate stock reports without changing records.

## Core Operations
1. Create a product with a unique SKU.
2. Retrieve a product by ID.
3. List active products with pagination.
4. Search products by name or SKU.
5. Update a product’s name, price, or reorder threshold.
6. Archive a product without deleting its stock history.
7. Record incoming stock for an active product.
8. Record outgoing stock for an active product.
9. View a product’s stock movement history.
10. Generate a low-stock report for active products at or below their reorder thresholds.

## Data Validation Rules
- A product needs a nonblank name, a unique SKU, and a price greater than zero.
- Stock levels and reorder thresholds must be nonnegative integers. New products start with zero stock.
- Each stock movement requires a positive whole-number quantity. Reject a withdrawal if it would make stock negative, including when withdrawals happen concurrently.
- Archived products cannot receive new stock movements, but their history remains available.
- List and search requests must use positive page numbers and a page size from 1 to 100.

## Non-Functional Requirements
- Latency: Target a 95th-percentile response time under 200 ms for product lookups and paginated lists under normal load.
- Authentication and authorization: Require a valid JWT for every operation. Only inventory staff can make changes; analysts have read-only access.
- Rate limits: Allow up to 100 requests per minute per authenticated user. Return HTTP 429 with a Retry-After header when exceeded.