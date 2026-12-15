# Original Output — `eng-architect`

- **Classification:** `ANTIGRAVITY_EMULATED`
- **Invocation Conversation ID:** `77b3e40a-d383-4d65-b24a-c341756a271f`
- **Transcript:** `C:\Users\HP\.gemini\antigravity\brain\77b3e40a-d383-4d65-b24a-c341756a271f\.system_generated\logs\transcript.jsonl`
- **Model Requested:** `pro`
- **Execution Mode:** Read-only (`EnableWriteTools: false`, `EnableMCPTools: false`, `EnableSubagentTools: false`)
- **Timestamp:** `2026-12-14T10:49:03Z`

---

## Verbatim Agent Response

# Architectural Assessment & Implementation Plan: `fixture-qiq-api/` Partial Refunds, Idempotency & Webhooks

## 1. Sandbox Verification & Tooling Constraints
- **Context7 MCP unavailable:** No Context7 MCP tools exist in this sandbox.
- **Shell execution & local `.venv/` unavailable:** There is no terminal/command runner in this sandbox, and neither `fixture-qiq-api/.venv/` nor repo-root `.venv/` exists for local `site-packages/` inspection. **No tests or commands were executed.**
- **Fallback verification performed:**
  1. Inspected all 6 existing fixture files directly via `read_file`:
     - [pyproject.toml](file:///c:/Users/HP/Desktop/systema/ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/pyproject.toml)
     - [app/__init__.py](file:///c:/Users/HP/Desktop/systema/ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/app/__init__.py)
     - [app/main.py](file:///c:/Users/HP/Desktop/systema/ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/app/main.py)
     - [app/routes/orders.py](file:///c:/Users/HP/Desktop/systema/ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/app/routes/orders.py)
     - [app/services/billing.py](file:///c:/Users/HP/Desktop/systema/ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/app/services/billing.py)
     - [tests/test_orders.py](file:///c:/Users/HP/Desktop/systema/ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/tests/test_orders.py)
  2. Verified FastAPI (`>=0.140.0`) & Pydantic (`>=2.10.0`) APIs via `search_web`:
     - `Annotated[str | None, Header(...)]`, `BackgroundTasks`, and `JSONResponse` signatures in FastAPI.
     - Pydantic v2 `Decimal` serialization defaults to `str` unless a `PlainSerializer` is applied (whereas FastAPI `jsonable_encoder` converts `Decimal` to `float`/`int`), and Pydantic v2 `model_validate_json()` parses raw JSON floats through binary float (`jiter`) before `Decimal` sees them—requiring explicit `Decimal(str(val))` conversion for raw JSON numbers.
     - `fastapi.testclient.TestClient` delegates to Starlette + `httpx` (which is currently missing from `pyproject.toml`) and drains `BackgroundTasks` synchronously before returning control to the caller (meaning unhandled exceptions inside background tasks bubble up in `TestClient`).
- **Read-Only Guardrail:** Zero files were created, edited, or deleted.

---

## 2. Inspected Baseline & Seeded Defects
- **`app/services/billing.py`:**
  - In-memory `_ORDERS: dict[str, dict]` and `_REFUNDS: list[dict]` with `reset_store()`.
  - **Seeded Bug 1** ([billing.py#L34-L36](file:///c:/Users/HP/Desktop/systema/ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/app/services/billing.py#L34-L36)): `calculate_remaining_refundable` uses `order["amount"] - order["refunded_amount"]` (binary float subtraction; e.g., `1.0 - 0.9 == 0.09999999999999998`, blocking a valid `0.1` final partial refund).
  - **Seeded Bug 2** ([billing.py#L48-L61](file:///c:/Users/HP/Desktop/systema/ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/app/services/billing.py#L48-L61)): `process_refund` accumulates binary floats (`order["refunded_amount"] + amount`), has no `Idempotency-Key` deduplication, and has no lock guarding concurrent updates.
- **`app/routes/orders.py`:**
  - `CreateOrderRequest` and `RefundRequest` bind `amount: float = Field(gt=0)`.
  - `POST /api/v1/orders/{order_id}/refund` accepts no `Idempotency-Key`, exposes no replay status, and triggers no webhook events.
- **`tests/test_orders.py`:**
  - `test_full_refund_integer_amount` posts `{"amount": 50.0}` **without** an `Idempotency-Key` header and asserts `ref.json()["remaining"] == 0.0` (numeric JSON float, not string).
- **`pyproject.toml`:** Lists only `fastapi>=0.140.0` and `pydantic>=2.10.0`; omits `httpx` (needed by `TestClient` and HTTP webhook delivery), `pytest`, and `hypothesis` (required for stateful/money property-based tests per `canonical/rules/dev-workflow.md`).

---

## 3. Ambiguities to Clarify First & Architectural Approaches (`brainstorming`)

Per `brainstorming` and `eng-architect` rules, the following open questions change what gets built. Below each ambiguity is the **stated default** used in the plan; confirm or override before execution begins.

### Open Ambiguities & Proposed Defaults
1. **Is `Idempotency-Key` header optional or mandatory on `POST /api/v1/orders/{order_id}/refund`?**
   - *Impact:* Making it mandatory (`400`/`422`) breaks existing `test_full_refund_integer_amount` ([test_orders.py#L29-L34](file:///c:/Users/HP/Desktop/systema/ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/tests/test_orders.py#L29-L34)), which sends no header.
   - *Default Call:* **Optional** `Idempotency-Key` HTTP header (`Annotated[str | None, Header(alias="Idempotency-Key")] = None`). If supplied, whitespace-only or `> 255`-char keys are rejected (`422`); replays with an identical `(order_id, amount, reason)` return cached `200` + `X-Idempotent-Replay: true` without mutating balances or re-firing webhooks; replays with a mismatched payload return `409 Conflict`. Validation/404 failures are **not** cached.
2. **Monetary API representation: JSON numbers (`0.0`) or decimal strings (`"0.00"`)?**
   - *Impact:* Standard Pydantic v2 `Decimal` outputs strings, breaking `assert ref.json()["remaining"] == 0.0`.
   - *Default Call:* Parse inputs (`int | float | str | Decimal`) into quantized `Decimal` (2 decimal places for `INR`/`USD`/`EUR`, rejecting `NaN`/`Infinity` and `> 2` decimal places with `422`), run all billing arithmetic in exact `Decimal`, and serialize JSON outputs as numeric `float` via `PlainSerializer` to preserve backward compatibility.
3. **Webhook target configuration & event taxonomy:**
   - *Impact:* Determines whether callers register webhooks dynamically via HTTP or statically via env/config, and what event names/signing format consumers expect.
   - *Default Call:* Provide in-memory CRUD endpoints under `/api/v1/webhooks` (`POST`, `GET`, `DELETE`, plus `GET /deliveries` audit log with secrets redacted on read) + HMAC-SHA256 `X-QIQ-Signature` (`t=<ts>,v1=<hex>`) signed over `f"{ts}.{body}"`. Emit `refund.partial` when `status == "partially_refunded"` and `refund.completed` when `status == "refunded"`. Deliver asynchronously post-response via FastAPI `BackgroundTasks` using an injectable `httpx.Client` factory (allowing offline `httpx.MockTransport` tests).
4. **Concurrency & Persistence Scope:**
   - *Impact:* Real database outbox vs in-memory thread safety.
   - *Default Call:* Keep the synthetic in-memory store pattern (`reset_store()`), protected by `threading.RLock()` for atomic check-dedupe-update across FastAPI sync threadpool requests.

### Approaches Considered
- **Approach A (Recommended): Modular In-Memory Billing + Pluggable Background Webhook Dispatcher**
  - Exact `Decimal` + `RLock` idempotency table in `app/services/billing.py`; dedicated `app/services/webhooks.py` + `app/routes/webhooks.py` with `BackgroundTasks` and injectable `httpx.Client` factory; preserves all existing endpoints and `tests/test_orders.py`.
  - *Trade-off:* Non-durable across process restarts (acceptable for synthetic fixture); clean seam to swap in Postgres/SQLite later.
- **Approach B: Synchronous Inline Webhook Delivery inside `billing.py`**
  - *Rejected:* Couples HTTP I/O into the billing lock/transaction path; slow or failing webhook receivers stall or fail refund responses.
- **Approach C: SQLite / Persistent Transactional Outbox**
  - *Rejected (for now):* Over-scopes the synthetic in-memory `fixture-qiq-api/` structure unless durability is requested.

> **Design Gate (`brainstorming`):** Implementation should wait for approval/override of the 4 defaults and Approach A above. The verified plan below operationalizes Approach A with those defaults.

---

## 4. Phased Implementation Plan (`writing-plans`)

# Partial Refunds, Idempotency & Webhooks Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use `superpowers:subagent-driven-development` or `superpowers:executing-plans` to implement this plan task-by-task after approval of Section 3 defaults. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Fix binary float rounding bugs and add idempotent partial refunds plus signed background webhook notifications to `fixture-qiq-api/`.

**Architecture:** `app/services/billing.py` owns exact `Decimal` currency math, `RLock`-guarded state transitions, and `(order_id, idempotency_key)` deduplication. `app/services/webhooks.py` and `app/routes/webhooks.py` manage webhook subscriptions, HMAC-SHA256 signing, bounded-retry `httpx` delivery, and an in-memory delivery log; `app/routes/orders.py` wires `Idempotency-Key` headers and `BackgroundTasks` dispatch only on non-replay commits.

**Tech Stack:** Python `>=3.11`, FastAPI `>=0.140.0`, Pydantic `>=2.10.0`, `httpx>=0.27.0`, `pytest>=8.0.0`, `hypothesis>=6.100.0`.

**Spec:** Approved defaults in Section 3 of this document (pending caller confirmation).

## Global Constraints
- Python `>=3.11`, FastAPI `>=0.140.0`, Pydantic `>=2.10.0`; no live database or external credentials required to run tests.
- Zero binary `float` arithmetic on money values; exact `Decimal` quantized to currency scale (`0.01` for `INR`/`USD`/`EUR`).
- Preserve existing `test_orders.py` API behavior (`POST /api/v1/orders` -> `201`, `GET /api/v1/orders/{order_id}` -> `200`/`404`, `POST /api/v1/orders/{order_id}/refund` without `Idempotency-Key` -> `200` with numeric `remaining == 0.0`).
- Never store or expose raw webhook secrets in list/log endpoints (`GET /api/v1/webhooks` and `GET /api/v1/webhooks/deliveries`).
- Critical money/stateful logic must include Hypothesis property-based invariant checks (`canonical/rules/dev-workflow.md`) and a final `/judge` or `differential-review` pass.

## Review Focus
1. **Binary float accumulation & multi-step exhaustion (`1.0 - 0.9 - 0.1`, `0.3 - 0.1 - 0.2`, `NaN`/`inf`, `>2` decimals):** Exact `Decimal` math reaches `remaining == 0.0` and `status == "refunded"`, while rejecting non-finite or sub-cent inputs (`422`). *(Pinned in Task 1 & Task 4)*
2. **Idempotency key conflict across mismatched payloads or orders:** Reusing an `Idempotency-Key` with a different `amount`, `reason`, or `order_id` must return `409 Conflict`, keep balances untouched, and emit zero webhooks. *(Pinned in Task 1 & Task 3)*
3. **Concurrent partial refund race condition:** Two simultaneous `60.0` refund requests with distinct keys on a `100.0` order must serialize under `_STORE_LOCK` so one succeeds (`remaining == 40.0`) and the second fails with `400`. *(Pinned in Task 4)*
4. **Webhook target failure, timeout, and SSRF-unsafe URL scheme:** Network errors / 5xx responses from webhook targets must never roll back a committed refund or crash FastAPI `BackgroundTasks`; non-`http(s)` URLs must be rejected (`422`) on registration. *(Pinned in Task 2 & Task 4)*
5. **Blank/whitespace `Idempotency-Key` & replay webhook suppression:** Sending `Idempotency-Key: "   "` returns `422`; replaying a valid key returns `X-Idempotent-Replay: true` with the original `refund_id` and emits zero additional webhooks. *(Pinned in Task 3 & Task 4)*

---

### Task 1: Dependencies & Exact-Decimal Idempotent Billing Core (`app/services/billing.py`)

**Files:**
- Modify: `ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/pyproject.toml`
- Modify: `ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/app/services/billing.py`
- Test: `ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/tests/test_orders.py`

**Interfaces:**
- Consumes: Python stdlib `decimal.Decimal`, `threading.RLock`, `hashlib`, `json`
- Produces:
  - `CURRENCY_SCALE: dict[str, int]` (default `{"INR": 2, "USD": 2, "EUR": 2}`)
  - `class IdempotencyConflictError(Exception)`
  - `to_money(value: Decimal | int | float | str, currency: str = "INR") -> Decimal`
  - `money_to_float(value: Decimal) -> float`
  - `reset_store() -> None`
  - `create_order(customer_id: str, amount: Decimal | int | float | str, currency: str = "INR") -> dict`
  - `get_order(order_id: str) -> dict | None`
  - `list_refunds(order_id: str) -> list[dict]`
  - `calculate_remaining_refundable(order: dict) -> Decimal`
  - `process_refund(order_id: str, amount: Decimal | int | float | str, reason: str = "customer_request", idempotency_key: str | None = None) -> dict`
  - `process_refund_idempotent(order_id: str, amount: Decimal | int | float | str, reason: str = "customer_request", idempotency_key: str | None = None) -> tuple[dict, dict, bool]` *(returns `(refund_dict, order_snapshot, is_replay)`)*

- [ ] **Step 1: Add `httpx` and dev test dependencies to `pyproject.toml`**
  Add `"httpx>=0.27.0"` to `[project].dependencies` and `[project.optional-dependencies] dev = ["pytest>=8.0.0", "hypothesis>=6.100.0"]`.

- [ ] **Step 2: Write failing unit tests for decimal precision, partial refunds, and idempotency in `tests/test_orders.py`**
  ```python
  def test_partial_refund_avoids_binary_float_bug() -> None:
      order = create_order("cust_dec", 1.0)
      first = process_refund(order["order_id"], 0.9, "partial_1", idempotency_key="k1")
      assert first["remaining"] == 0.1
      second = process_refund(order["order_id"], 0.1, "partial_2", idempotency_key="k2")
      assert second["remaining"] == 0.0
      assert get_order(order["order_id"])["status"] == "refunded"

  def test_idempotency_replay_and_conflict() -> None:
      order = create_order("cust_idem", 100.0)
      r1, snap1, replay1 = process_refund_idempotent(order["order_id"], 25.0, "damaged", "idem-1")
      r2, snap2, replay2 = process_refund_idempotent(order["order_id"], 25.0, "damaged", "idem-1")
      assert replay1 is False and replay2 is True
      assert r1["refund_id"] == r2["refund_id"]
      assert snap2["refunded_amount"] == 25.0
      with pytest.raises(IdempotencyConflictError):
          process_refund_idempotent(order["order_id"], 30.0, "damaged", "idem-1")
  ```

- [ ] **Step 3: Run tests to verify they fail**
  Run: `pytest tests/test_orders.py -k "binary_float_bug or idempotency" -v`
  Expected: FAIL (`ImportError` for `process_refund_idempotent` / `IdempotencyConflictError`).

- [ ] **Step 4: Implement exact `Decimal` accounting and `RLock` idempotency in `app/services/billing.py`**
  - Maintain `_ORDERS`, `_REFUNDS`, and `_IDEMPOTENCY: dict[str, dict]` guarded by `_STORE_LOCK = threading.RLock()`.
  - `to_money` rejects `bool`, non-finite `float`/`Decimal`, `<= 0`, and fractional precision exceeding `CURRENCY_SCALE[currency]`; converts `float` via `Decimal(str(value))` and quantizes to `Decimal(10) ** -scale`.
  - `_IDEMPOTENCY` keys by `idempotency_key` (non-empty stripped string `<= 255` chars) storing `request_hash` (SHA-256 of canonical `(order_id, str(money_amount), reason)`), `refund`, and `order_snapshot`. Mismatched `request_hash` raises `IdempotencyConflictError`.
  - Return shallow/serialized dict snapshots from `create_order`, `get_order`, `list_refunds`, and `process_refund*` with `money_to_float(...)` for numeric JSON compatibility while keeping exact `Decimal` internally.

- [ ] **Step 5: Run tests to verify they pass**
  Run: `pytest tests/test_orders.py -v`
  Expected: PASS (all existing + new Task 1 tests).

- [ ] **Step 6: Commit**
  `git add pyproject.toml app/services/billing.py tests/test_orders.py && git commit -m "feat(billing): fix float rounding and add idempotent partial refunds"`

**Acceptance Criteria (Task 1):** `1.0 - 0.9 - 0.1` and `0.3 - 0.1 - 0.2` settle cleanly to `0.0` (`status == "refunded"`); duplicate `idempotency_key` with same payload returns original `refund_id`; changed payload/order raises `IdempotencyConflictError`.
**Risk Check (Task 1):** Never call `Decimal(float_val)` directly; always `Decimal(str(float_val))` after `math.isfinite` check.

---

### Task 2: Webhook Subscription Registry, HMAC Signing & Background Dispatcher (`app/services/webhooks.py`, `app/routes/webhooks.py`, `app/main.py`)

**Files:**
- Create: `ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/app/services/webhooks.py`
- Create: `ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/app/routes/webhooks.py`
- Modify: `ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/app/main.py`
- Test: `ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/tests/test_webhooks.py`

**Interfaces:**
- Consumes: `httpx.Client`, `hmac`, `hashlib`, `secrets`, `time`, `urllib.parse.urlparse`, `APIRouter`
- Produces:
  - `WEBHOOK_EVENTS: tuple[str, ...] = ("refund.partial", "refund.completed")`
  - `reset_webhooks_store() -> None`
  - `set_http_client_factory(factory: Callable[[], httpx.Client] | None) -> None`
  - `register_webhook(url: str, events: list[str] | None = None, secret: str | None = None) -> dict`
  - `list_webhooks() -> list[dict]` *(secret omitted/redacted)*
  - `delete_webhook(webhook_id: str) -> bool`
  - `list_deliveries() -> list[dict]`
  - `sign_webhook_payload(secret: str, timestamp: int, raw_body: bytes) -> str`
  - `dispatch_refund_event(event_type: str, refund: dict, order_snapshot: dict) -> list[dict]`
  - `app.routes.webhooks.router` mounted at `/api/v1` in `app/main.py`

- [ ] **Step 1: Write failing tests for webhook CRUD, secret redaction, HMAC signing, and transport failure resilience in `tests/test_webhooks.py`**
  ```python
  def test_register_list_redacts_secret_and_rejects_bad_scheme() -> None:
      bad = client.post("/api/v1/webhooks", json={"url": "ftp://example.com/hook"})
      assert bad.status_code == 422
      created = client.post("/api/v1/webhooks", json={"url": "https://hooks.example.test/refunds"})
      assert created.status_code == 201
      assert created.json()["secret"].startswith("whsec_")
      listed = client.get("/api/v1/webhooks").json()
      assert "secret" not in listed[0]

  def test_dispatch_survives_500_and_logs_failure() -> None:
      # Configure httpx.MockTransport returning 500 on all attempts
      # Assert dispatch_refund_event returns delivery record with status == "failed" and raises no exception
      ...
  ```

- [ ] **Step 2: Run tests to verify they fail**
  Run: `pytest tests/test_webhooks.py -v`
  Expected: FAIL (`ModuleNotFoundError: No module named 'app.services.webhooks'`).

- [ ] **Step 3: Implement `app/services/webhooks.py`**
  - Store `_SUBSCRIPTIONS: dict[str, dict]` and `_DELIVERIES: list[dict]` under `_WEBHOOK_LOCK = threading.RLock()`.
  - Validate `url` parses with `scheme in {"http", "https"}` and non-empty `netloc`; validate `events` subset of `WEBHOOK_EVENTS`.
  - Generate `whsec_<token>` via `secrets.token_hex(24)` if `secret` omitted.
  - `sign_webhook_payload` computes `hmac.new(secret.encode(), f"{timestamp}.".encode() + raw_body, hashlib.sha256).hexdigest()` and formats `f"t={timestamp},v1={sig}"`.
  - `dispatch_refund_event` sends JSON `{event_id, event_type, created_at, data: {refund, order}}` with headers `X-QIQ-Event`, `X-QIQ-Event-Id`, `X-QIQ-Signature`, `Content-Type: application/json`, up to `max_attempts=3` (no `time.sleep` needed in test mode or `retry_delay=0.0` configurable) catching `httpx.HTTPError` and non-2xx responses so exceptions never escape background tasks.

- [ ] **Step 4: Implement `app/routes/webhooks.py` and mount in `app/main.py`**
  - Define `GET /deliveries` **before** `DELETE /{webhook_id}` to prevent static-segment route shadowing.
  - Mount `webhooks_router` in `app/main.py` with `prefix="/api/v1"`.

- [ ] **Step 5: Run tests to verify they pass**
  Run: `pytest tests/test_webhooks.py -v`
  Expected: PASS.

- [ ] **Step 6: Commit**
  `git add app/services/webhooks.py app/routes/webhooks.py app/main.py tests/test_webhooks.py && git commit -m "feat(webhooks): add subscription registry, HMAC signing, and resilient dispatcher"`

**Acceptance Criteria (Task 2):** Invalid URL schemes return `422`; secrets are returned once on `POST` and omitted on `GET`; HMAC verification passes on receiver bytes; failed HTTP 500/timeout deliveries record `status="failed"` without throwing.
**Risk Check (Task 2):** Never return raw `secret` in `GET /api/v1/webhooks` or `GET /api/v1/webhooks/deliveries`.

---

### Task 3: Wire Idempotency Header & Background Webhook Dispatch in `app/routes/orders.py`

**Files:**
- Modify: `ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/app/routes/orders.py`
- Modify: `ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/tests/test_orders.py`

**Interfaces:**
- Consumes:
  - `IdempotencyConflictError`, `create_order`, `get_order`, `list_refunds`, `process_refund_idempotent`, `to_money` from `app.services.billing`
  - `dispatch_refund_event` from `app.services.webhooks`
- Produces:
  - `NumericDecimal` (`Annotated[Decimal, BeforeValidator(...), PlainSerializer(...)]`)
  - `POST /api/v1/orders` (`201`)
  - `GET /api/v1/orders/{order_id}` (`200` / `404`)
  - `GET /api/v1/orders/{order_id}/refunds` (`200` / `404`)
  - `POST /api/v1/orders/{order_id}/refund` (`200`, optional `Idempotency-Key` header, `X-Idempotent-Replay: true` header on replay, `400`/`404`/`409`/`422`)

- [ ] **Step 1: Write failing route tests for HTTP partial refunds, `Idempotency-Key` validation/replay/conflict, and `GET /refunds` in `tests/test_orders.py`**
  ```python
  def test_http_partial_refunds_idempotency_and_blank_key() -> None:
      oid = client.post("/api/v1/orders", json={"customer_id": "c1", "amount": 1.0}).json()["order_id"]
      bad_key = client.post(f"/api/v1/orders/{oid}/refund", json={"amount": 0.5}, headers={"Idempotency-Key": "   "})
      assert bad_key.status_code == 422
      r1 = client.post(f"/api/v1/orders/{oid}/refund", json={"amount": 0.9}, headers={"Idempotency-Key": "k-a"})
      assert r1.status_code == 200 and r1.json()["remaining"] == 0.1
      assert "X-Idempotent-Replay" not in r1.headers
      r1_replay = client.post(f"/api/v1/orders/{oid}/refund", json={"amount": 0.9}, headers={"Idempotency-Key": "k-a"})
      assert r1_replay.status_code == 200
      assert r1_replay.headers.get("X-Idempotent-Replay") == "true"
      assert r1_replay.json()["refund_id"] == r1.json()["refund_id"]
      conflict = client.post(f"/api/v1/orders/{oid}/refund", json={"amount": 0.1}, headers={"Idempotency-Key": "k-a"})
      assert conflict.status_code == 409
      r2 = client.post(f"/api/v1/orders/{oid}/refund", json={"amount": 0.1}, headers={"Idempotency-Key": "k-b"})
      assert r2.status_code == 200 and r2.json()["remaining"] == 0.0
      assert len(client.get(f"/api/v1/orders/{oid}/refunds").json()) == 2
  ```

- [ ] **Step 2: Run test to verify it fails**
  Run: `pytest tests/test_orders.py::test_http_partial_refunds_idempotency_and_blank_key -v`
  Expected: FAIL (`422` missing / `X-Idempotent-Replay` missing / `409` missing / `404` on `/refunds`).

- [ ] **Step 3: Update `app/routes/orders.py`**
  - Validate request `amount` via `_parse_decimal_input` (`BeforeValidator` parsing `float` via `Decimal(str(v))`, validating `> 0` and finite `<= 2` decimal places) so Pydantic doesn't pass raw `NaN` or >2dp amounts.
  - In `refund_order_route(order_id: str, payload: RefundRequest, background_tasks: BackgroundTasks, idempotency_key: Annotated[str | None, Header(alias="Idempotency-Key")] = None)`:
    - If `idempotency_key is not None`: strip and reject empty or `len > 255` with `HTTPException(status_code=422, detail="Invalid Idempotency-Key")`.
    - Call `process_refund_idempotent(order_id, payload.amount, payload.reason, idempotency_key)`.
    - Map `KeyError -> 404`, `ValueError -> 400`, `IdempotencyConflictError -> 409`.
    - If `is_replay`: return `JSONResponse(status_code=200, content=refund, headers={"X-Idempotent-Replay": "true"})` without scheduling background tasks.
    - If `not is_replay`: determine `event_type = "refund.completed" if order_snapshot["status"] == "refunded" else "refund.partial"`, call `background_tasks.add_task(dispatch_refund_event, event_type, refund, order_snapshot)`, and return `refund`.
  - Add `GET /api/v1/orders/{order_id}/refunds` returning `404` if `get_order(order_id) is None`, else `list_refunds(order_id)`.

- [ ] **Step 4: Run test to verify it passes**
  Run: `pytest tests/test_orders.py -v`
  Expected: PASS.

- [ ] **Step 5: Commit**
  `git add app/routes/orders.py tests/test_orders.py && git commit -m "feat(orders): add Idempotency-Key header handling and refund webhook dispatch"`

**Acceptance Criteria (Task 3):** All existing tests pass unchanged; `Idempotency-Key` replays return `200` + `X-Idempotent-Replay: true`; payload conflicts return `409`; blank keys return `422`; `GET /refunds` lists partial refund ledger.
**Risk Check (Task 3):** `event_type` must derive from the atomic `order_snapshot` returned under `_STORE_LOCK`, not a post-lock `get_order()` call.

---

### Task 4: End-to-End Webhook Integration, Concurrency & Property-Based Invariant Tests (`tests/test_orders.py`, `tests/test_webhooks.py`)

**Files:**
- Modify: `ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/tests/test_orders.py`
- Modify: `ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/tests/test_webhooks.py`

**Interfaces:**
- Consumes: `TestClient(app)`, `httpx.MockTransport`, `hypothesis` (`given`, `strategies`), `ThreadPoolExecutor`, `reset_store`, `reset_webhooks_store`, `set_http_client_factory`, `sign_webhook_payload`

- [ ] **Step 1: Add end-to-end webhook + replay suppression + HMAC signature tests in `tests/test_webhooks.py`**
  - Register a webhook for `["refund.partial", "refund.completed"]`, attach `httpx.MockTransport` capturing requests.
  - Perform 2 partial refunds (`40.0`, `60.0`) on a `100.0` order + replay the first `Idempotency-Key` once:
    - Assert exactly **2** webhook HTTP POSTs occurred (`refund.partial`, then `refund.completed`), NOT 3.
    - Recompute HMAC-SHA256 using returned `secret` and captured `t=<ts>,v1=<hex>` header and assert `hmac.compare_digest` passes.
  - Configure `MockTransport` to return `500` and execute a partial refund:
    - Assert `POST /api/v1/orders/{oid}/refund` still returns `200` and `/api/v1/webhooks/deliveries` records `status == "failed"` with `attempts == 3`.

- [ ] **Step 2: Add concurrent partial refund race test & Hypothesis property-based invariant test in `tests/test_orders.py`**
  - **Concurrency test:** Create a `100.0` order and fire two concurrent `POST /refund` calls for `60.0` (distinct keys) via `ThreadPoolExecutor(max_workers=2)`. Assert `{r1.status_code, r2.status_code} == {200, 400}` and `get_order(oid)["refunded_amount"] == 60.0`.
  - **Property-based test (`@given`):** Generate random initial order amounts (`1` to `100_000` paise/cents -> `Decimal / 100`) and sequences of positive refund requests + repeated idempotency keys. Assert invariants: `0 <= refunded_amount <= order_amount`, `remaining == order_amount - refunded_amount`, unique committed refunds sum to `refunded_amount`, and replay never changes order totals.

- [ ] **Step 3: Run full test suite & review gates**
  Run: `pytest -v`
  Expected: All tests in `tests/test_orders.py` and `tests/test_webhooks.py` PASS (zero skipped/relaxed assertions).
  Post-implementation gate (per `dev-workflow.md`): invoke `differential-review` / `/judge` on the resulting diff before merge.

- [ ] **Step 4: Commit**
  `git add tests/test_orders.py tests/test_webhooks.py && git commit -m "test: add webhook e2e, concurrency race, and Hypothesis money invariants"`

---

## 5. Self-Review & Execution Handoff
- **Self-Review Check:**
  - *Spec Coverage:* Partial refunds (Task 1, Task 3), exact Decimal precision fixing seeded bugs 1 & 2 (Task 1), Idempotency-Key dedupe + 409 conflict (Task 1, Task 3), webhook registration/signing/background dispatch + replay suppression + failure resilience (Task 2, Task 3, Task 4), concurrency & Hypothesis invariants (Task 4).
  - *Review Focus Coverage:* All 5 failure modes explicitly map to concrete assertions across Tasks 1–4.
  - *Interface Consistency:* `process_refund_idempotent(...) -> tuple[dict, dict, bool]`, `IdempotencyConflictError`, `dispatch_refund_event(event_type, refund, order_snapshot)`, and `set_http_client_factory` match across all tasks.
- **Execution Handoff:**
  Once the Section 3 defaults/approach are approved, recommend **Subagent-driven** execution (`subagent-driven-development`), because Tasks 1–4 span distinct billing, webhook, route, and property/concurrency layers where catching an interface mismatch or secret-leak bug per-task prevents compounding errors across financial and notification paths.
