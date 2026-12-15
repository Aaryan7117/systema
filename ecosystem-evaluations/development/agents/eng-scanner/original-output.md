# Original Output — `eng-scanner`

- **Classification:** `ANTIGRAVITY_EMULATED`
- **Invocation Conversation ID:** `29055e60-82ad-4ee9-9260-6c8c30e27cec`
- **Transcript:** `C:\Users\HP\.gemini\antigravity\brain\29055e60-82ad-4ee9-9260-6c8c30e27cec\.system_generated\logs\transcript.jsonl`
- **Model Requested:** `flash_lite`
- **Execution Mode:** Read-only (`EnableWriteTools: false`, `EnableMCPTools: false`, `EnableSubagentTools: false`)
- **Timestamp:** `2026-12-14T10:45:24Z`

---

## Verbatim Agent Response

## Functional Evaluation Summary (`fixture-qiq-api`)

### 1. FastAPI Route Handlers Mapping
- **Health Check**:
  - File: [`app/main.py`](file:///c:/Users/HP/Desktop/systema/ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/app/main.py#L9-L11)
  - Method / Path: `GET /health`
  - Line Range: `9-11`
- **Create Order**:
  - File: [`app/routes/orders.py`](file:///c:/Users/HP/Desktop/systema/ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/app/routes/orders.py#L20-L22)
  - Method / Path: `POST /api/v1/orders`
  - Line Range: `20-22` (Status Code: `201`)
- **Get Order**:
  - File: [`app/routes/orders.py`](file:///c:/Users/HP/Desktop/systema/ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/app/routes/orders.py#L25-L30)
  - Method / Path: `GET /api/v1/orders/{order_id}`
  - Line Range: `25-30`
- **Refund Order**:
  - File: [`app/routes/orders.py`](file:///c:/Users/HP/Desktop/systema/ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/app/routes/orders.py#L33-L40)
  - Method / Path: `POST /api/v1/orders/{order_id}/refund`
  - Line Range: `33-40`

---

### 2. `create_order` and `process_refund` Definitions & Call Sites
- **`create_order`**:
  - **Definition**: [`app/services/billing.py`](file:///c:/Users/HP/Desktop/systema/ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/app/services/billing.py#L16-L27) (Lines `16-27`)
  - **Call Sites**:
    - [`app/routes/orders.py`](file:///c:/Users/HP/Desktop/systema/ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/app/routes/orders.py#L22) (Line `22`, inside `create_order_route`)
    - [`app/tests/test_orders.py`](file:///c:/Users/HP/Desktop/systema/ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/tests/test_orders.py#L20,L30) (Lines `20`, `30`, inside test functions)
- **`process_refund`**:
  - **Definition**: [`app/services/billing.py`](file:///c:/Users/HP/Desktop/systema/ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/app/services/billing.py#L39-L63) (Lines `39-63`)
  - **Call Sites**:
    - [`app/routes/orders.py`](file:///c:/Users/HP/Desktop/systema/ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/app/routes/orders.py#L36) (Line `36`, inside `refund_order_route`)
    - [`app/tests/test_orders.py`](file:///c:/Users/HP/Desktop/systema/ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/tests/test_orders.py#L32) (Line `32`, inside `test_full_refund_integer_amount`)

---

### 3. Log Error Patterns (`logs/app-events.jsonl`)
Analyzed 120 log entries from [`logs/app-events.jsonl`](file:///c:/Users/HP/Desktop/systema/ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/logs/app-events.jsonl#L1-L120):
- **Status Code Breakdown**:
  - `200 OK`: 108 occurrences (endpoints: `/api/v1/orders`)
  - `404 Not Found`: 2 occurrences (endpoints: `/api/v1/orders/{id}`) — Error type: `OrderNotFound`
  - `500 Internal Server Error`: 10 occurrences total:
    - 6 occurrences on `/api/v1/orders/{id}/refund` — Error type: `ZeroDivisionOrRoundingDrift`
    - 3 occurrences on `/api/v1/orders` — Error type: `DBPoolTimeout`
    - 1 occurrence on `/health` — Error type: `HealthProbeTimeout`
