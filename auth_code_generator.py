import hmac
import hashlib
import datetime
import json
import os

SCHOOL_CODE = os.getenv("SCHOOL_CODE", "BMGIA")
VALID_DOC_TYPES = {"FEE", "NTC", "CRT", "DOC"}
AUDIT_LOG_FILE = os.getenv("AUDIT_LOG_PATH", "audit_log.json")


def _get_secret_key(secret_key: str | None = None) -> str:
    key = secret_key or os.getenv("BMGIA_ADMIN_SECRET_KEY")
    if not key:
        raise RuntimeError(
            "BMGIA_ADMIN_SECRET_KEY is not set. Configure it in your local .env file."
        )
    return key


def generate_auth_code(doc_type: str, reference_id: str, secret_key: str | None = None) -> dict:
    """
    Generates a tamper-resistant Secret School Authorization Code.
    Format: BMGIA-YYMM-TYPE-XXXX
    """
    if doc_type not in VALID_DOC_TYPES:
        raise ValueError(f"Invalid doc_type. Must be one of {VALID_DOC_TYPES}")

    key = _get_secret_key(secret_key)
    now = datetime.datetime.now()
    yymm = now.strftime("%y%m")
    payload = f"{SCHOOL_CODE}:{yymm}:{doc_type}:{reference_id}".encode("utf-8")
    digest = hmac.new(key.encode("utf-8"), payload, hashlib.sha256).hexdigest().upper()
    token = digest[:4]

    auth_code = f"{SCHOOL_CODE}-{yymm}-{doc_type}-{token}"
    record = {
        "auth_code": auth_code,
        "doc_type": doc_type,
        "reference_id": reference_id,
        "generated_on": now.strftime("%d/%m/%Y %H:%M:%S"),
        "status": "VALID",
    }
    _append_audit_log(record)
    return record


def verify_auth_code(auth_code: str, reference_id: str, secret_key: str | None = None) -> bool:
    """
    Verifies whether an Auth Code was genuinely issued for the given reference_id.
    """
    try:
        school, yymm, doc_type, provided_token = auth_code.strip().split("-")
    except ValueError:
        return False

    if school != SCHOOL_CODE or doc_type not in VALID_DOC_TYPES:
        return False

    key = _get_secret_key(secret_key)
    payload = f"{school}:{yymm}:{doc_type}:{reference_id}".encode("utf-8")
    expected_token = hmac.new(key.encode("utf-8"), payload, hashlib.sha256).hexdigest().upper()[:4]
    return hmac.compare_digest(provided_token, expected_token)


def _append_audit_log(record: dict) -> None:
    logs = []
    if os.path.exists(AUDIT_LOG_FILE):
        with open(AUDIT_LOG_FILE, "r", encoding="utf-8") as f:
            logs = json.load(f)
    logs.append(record)
    with open(AUDIT_LOG_FILE, "w", encoding="utf-8") as f:
        json.dump(logs, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    # Local test using temporary key (never hardcode production keys)
    test_key = os.getenv("BMGIA_ADMIN_SECRET_KEY", "LOCAL_TEST_KEY")
    sample = generate_auth_code("FEE", "RCPT-1001", secret_key=test_key)
    print("Generated:", sample)
    print("Verified:", verify_auth_code(sample["auth_code"], "RCPT-1001", secret_key=test_key))
