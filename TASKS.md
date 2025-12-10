# Tasks: Orders Mini-Service Refactor

This document tracks the issues identified in `CRITIQUE.md` and their resolution status.

---

## Critical Bugs

- [x] **Fix sort order** (order_service.py:28) - Add `reverse=True` so priority orders appear first
- [x] **Fix type mismatch** - Either use `ProcessedOrder` dataclass instances or fix return type annotations
- [x] **Fix sorting lambda** - Ensure sorting works with the actual return type (dict or dataclass)

---

## Type System Cleanup

- [x] **Fix `OrderDict` type alias** - Values are `int | bool`, not just `int`
- [x] **Remove or fix `PriorityFlag`** - Currently misleading (suggests string, but priority is bool)
- [x] **Fix function signature** - Remove invalid `PriorityFlag` from Union, handle `None` properly
- [x] **Remove `# type: ignore` comments** - Fix underlying issues instead of suppressing

---

## Validation & Error Handling

- [x] **Add guard for `None` input** - Return empty list or raise clear error
- [x] **Add guard for empty list** - Handle gracefully
- [ ] **Validate items are dicts** - Guard against non-dict items in list
- [ ] **Validate `amount` type** - Ensure it's numeric before comparison

---

## Data Consistency

- [x] **Consistent response schema** - Add `priority` field to error responses

---

## Code Quality

- [x] **Remove code duplication** - Consolidate success path logic into single statement
- [x] **Clean up wrapper function** - Either add value to `process_data()` or remove it
- [x] **Fix boolean comparison** - Use truthiness instead of `== True`
- [x] **Improve naming** - Rename `data` to `orders`, clarify function names

---

## Test Coverage

- [x] **Empty list input**
- [ ] **`None` input**
- [ ] **Missing `id` field**
- [x] **Missing `priority` field** (should default to False)
- [x] **Missing `amount` field**
- [ ] **Non-numeric `amount` values**
- [x] **Negative amounts**
- [ ] **Zero amounts**
- [x] **Priority sort order verification**
- [x] **All priority orders**
- [ ] **All invalid orders**
- [ ] **Mixed valid/invalid orders**

---

## Documentation

- [x] **Add docstrings** to public functions
- [ ] **Document input schema** expectations
- [ ] **Document error handling** strategy

---

## CLI

- [ ] **Fix fallback data** in app.py to match sample_orders.json schema

---

## Verification

- [x] **pyright passes** - Static type checking
- [x] **pytest passes** - All tests green
- [x] **CLI works** - `python -m src.app` runs correctly
