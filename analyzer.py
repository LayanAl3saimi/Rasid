import os
import hashlib
import mimetypes
import re


# استخراج النصوص القابلة للقراءة من ملف Firmware
def extract_strings(file_path):

    strings = []

    with open(file_path, "rb") as firmware:
        content = firmware.read()

    matches = re.findall(rb"[\x20-\x7E]{5,}", content)

    for match in matches:
        strings.append(match.decode("ascii", errors="ignore"))

    return strings


# اكتشاف المؤشرات الأمنية
def detect_security_indicators(strings):

    indicators = {
        "possible_credentials": [],
        "ip_addresses": [],
        "urls": [],
        "debug_indicators": []
    }

    patterns = {
        "possible_credentials": [
            r"password",
            r"passwd",
            r"username",
            r"admin"
        ],

        "ip_addresses": [
            r"\b(?:\d{1,3}\.){3}\d{1,3}\b"
        ],

        "urls": [
            r"https?://[^\s\"']+"
        ],

        "debug_indicators": [
            r"debug",
            r"telnet",
            r"ssh",
            r"console"
        ]
    }

    for text in strings:

        for category, expressions in patterns.items():

            for pattern in expressions:

                if re.search(pattern, text, re.IGNORECASE):

                    if text not in indicators[category]:
                        indicators[category].append(text)

    return indicators


# حساب مستوى الخطورة
def calculate_risk(indicators):

    score = 0

    score += len(indicators["possible_credentials"]) * 3
    score += len(indicators["debug_indicators"]) * 2
    score += len(indicators["ip_addresses"])
    score += len(indicators["urls"])

    if score >= 5:

        return {
            "level": "مرتفع",
            "score": score,
            "color": "red"
        }

    elif score >= 2:

        return {
            "level": "متوسط",
            "score": score,
            "color": "orange"
        }

    else:

        return {
            "level": "منخفض",
            "score": score,
            "color": "green"
        }


# تحليل ملف Firmware
def analyze_firmware(file_path):

    if not os.path.exists(file_path):

        return {
            "status": "error",
            "message": "الملف غير موجود."
        }

    file_size = os.path.getsize(file_path)

    # حساب البصمة الرقمية SHA-256
    sha256_hash = hashlib.sha256()

    with open(file_path, "rb") as firmware:

        for chunk in iter(lambda: firmware.read(4096), b""):
            sha256_hash.update(chunk)

    file_hash = sha256_hash.hexdigest()

    # استخراج النصوص
    strings = extract_strings(file_path)

    # اكتشاف المؤشرات الأمنية
    security_indicators = detect_security_indicators(strings)

    # حساب مستوى الخطورة
    risk = calculate_risk(security_indicators)

    file_name = os.path.basename(file_path)
    file_type = mimetypes.guess_type(file_name)[0]

    return {
        "status": "success",
        "filename": file_name,
        "file_size": file_size,
        "file_size_kb": round(file_size / 1024, 2),
        "file_type": file_type or "غير معروف",
        "sha256": file_hash,
        "security_indicators": security_indicators,
        "risk": risk
    }