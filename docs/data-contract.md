| Field | Contract after normalization |
| --- | --- |
| `trans_num` | Nonempty source transaction identifier, stored as a string. If a source has no identifier, document and test a stable key instead. |
| `transaction_time` | UTC timestamp. Convert `current_time` from epoch milliseconds when supplied; for `trans_date_trans_time`, document the source timezone before conversion. |
| `amt` | Finite, nonnegative number, in the source's documented currency/unit. Do not invent a currency conversion. |
| `merchant`, `category` | Strings with an explicit missing-value policy. |
| `customer_ref` | Pseudonymized customer identifier, added in part 3 if linking customers is necessary. Raw card numbers must not reach shared exports. |
| `cc_num` | Sensitive card number. Kept only in restricted Bronze and `rejected/` storage; never copied to Silver, Gold or logs. |