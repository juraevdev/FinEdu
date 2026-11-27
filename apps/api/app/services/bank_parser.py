"""Smart bank statement parser — CSV / XLSX → payment candidates."""

from __future__ import annotations

import csv
import io
import re
from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from typing import BinaryIO

from openpyxl import load_workbook

PINFL_RE = re.compile(r"(?<!\d)(\d{14})(?!\d)")
CONTRACT_RE = re.compile(r"(?:shartnoma|контракт|dogovor|contract)[^\d]{0,12}(\d{4,})", re.I)


@dataclass
class ParsedRow:
    paid_at: date
    amount: Decimal
    purpose_raw: str
    payer_name: str | None
    external_tx_id: str | None
    pinfl: str | None
    contract_hint: str | None


def _parse_date(value: object) -> date | None:
    if value is None or value == "":
        return None
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    text = str(value).strip()
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y", "%Y.%m.%d"):
        try:
            return datetime.strptime(text[:10], fmt).date()
        except ValueError:
            continue
    return None


def _parse_amount(value: object) -> Decimal | None:
    if value is None or value == "":
        return None
    if isinstance(value, (int, float, Decimal)):
        return Decimal(str(value))
    text = str(value).strip().replace(" ", "").replace(",", ".")
    text = re.sub(r"[^\d.\-]", "", text)
    try:
        return Decimal(text)
    except InvalidOperation:
        return None


def _extract_ids(purpose: str) -> tuple[str | None, str | None]:
    pinfl_m = PINFL_RE.search(purpose)
    contract_m = CONTRACT_RE.search(purpose)
    return (
        pinfl_m.group(1) if pinfl_m else None,
        contract_m.group(1) if contract_m else None,
    )


def _normalize_headers(headers: list[str]) -> dict[str, int]:
    mapping: dict[str, int] = {}
    aliases = {
        "date": ["date", "sana", "дата", "oper_date", "valuedate"],
        "amount": ["amount", "summa", "сумма", "sum"],
        "purpose": ["purpose", "назначение", "maqsad", "description", "details", "naznacheniye"],
        "payer": ["payer", "плательщик", "to'lovchi", "tolovchi", "name"],
        "tx_id": ["tx_id", "doc_number", "номер", "document", "id", "reference"],
    }
    for idx, raw in enumerate(headers):
        key = re.sub(r"\s+", "", str(raw).lower())
        for canon, names in aliases.items():
            if any(n.replace(" ", "") in key or key in n.replace(" ", "") for n in names):
                mapping[canon] = idx
    return mapping


def parse_csv(content: bytes) -> list[ParsedRow]:
    text = content.decode("utf-8-sig", errors="replace")
    reader = csv.reader(io.StringIO(text))
    rows = list(reader)
    if not rows:
        return []
    header_map = _normalize_headers(rows[0])
    # Fallback positional: date, amount, purpose, payer, tx
    if "date" not in header_map:
        header_map = {"date": 0, "amount": 1, "purpose": 2, "payer": 3, "tx_id": 4}
        data_rows = rows
    else:
        data_rows = rows[1:]
    return _rows_from_matrix(data_rows, header_map)


def parse_xlsx(content: bytes) -> list[ParsedRow]:
    wb = load_workbook(filename=io.BytesIO(content), read_only=True, data_only=True)
    ws = wb.active
    matrix = [[cell for cell in row] for row in ws.iter_rows(values_only=True)]
    if not matrix:
        return []
    headers = [str(c or "") for c in matrix[0]]
    header_map = _normalize_headers(headers)
    if "date" not in header_map:
        header_map = {"date": 0, "amount": 1, "purpose": 2, "payer": 3, "tx_id": 4}
        data_rows = matrix
    else:
        data_rows = matrix[1:]
    return _rows_from_matrix(data_rows, header_map)


def _rows_from_matrix(data_rows: list, header_map: dict[str, int]) -> list[ParsedRow]:
    out: list[ParsedRow] = []
    for row in data_rows:
        if not row or all(c is None or str(c).strip() == "" for c in row):
            continue

        def cell(name: str) -> object:
            idx = header_map.get(name)
            if idx is None or idx >= len(row):
                return None
            return row[idx]

        paid_at = _parse_date(cell("date"))
        amount = _parse_amount(cell("amount"))
        if not paid_at or amount is None or amount <= 0:
            continue
        purpose = str(cell("purpose") or "")
        payer = str(cell("payer") or "") or None
        tx = str(cell("tx_id") or "") or None
        pinfl, contract_hint = _extract_ids(purpose)
        out.append(
            ParsedRow(
                paid_at=paid_at,
                amount=amount,
                purpose_raw=purpose,
                payer_name=payer,
                external_tx_id=tx,
                pinfl=pinfl,
                contract_hint=contract_hint,
            )
        )
    return out


def parse_upload(filename: str, fileobj: BinaryIO) -> list[ParsedRow]:
    content = fileobj.read()
    lower = filename.lower()
    if lower.endswith(".csv"):
        return parse_csv(content)
    if lower.endswith(".xlsx") or lower.endswith(".xlsm"):
        return parse_xlsx(content)
    raise ValueError("Faqat .csv yoki .xlsx qo‘llab-quvvatlanadi")
