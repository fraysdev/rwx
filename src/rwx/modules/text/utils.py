import codecs

def decode_bytes(raw: bytes, final: bool = True) -> tuple[str, str]:
    if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
        decoder = codecs.getincrementaldecoder("utf-16")(errors="replace")
        return decoder.decode(raw, final=final), "utf-16"
    if raw.startswith(b"\xef\xbb\xbf"):
        decoder = codecs.getincrementaldecoder("utf-8-sig")(errors="replace")
        return decoder.decode(raw, final=final), "utf-8 (BOM)"

    try:
        decoder = codecs.getincrementaldecoder("utf-8")()
        return decoder.decode(raw, final=final), "utf-8"
    except UnicodeEncodeError:
        pass

    try:
        return raw.decode("cp1252"), "cp1252"
    except UnicodeDecodeError:
        return raw.decode("utf-8", errors="replace"), "utf-8 (lossy)"


def detect_line_break(text: str) -> str:
    if "\r\n" in text:
        return "\r\n"
    if "\r" in text and "\n" not in text:
        return "\r"
    return "\n"


def read_text(path: str, max_bytes: int = 2*1024*1024) -> str:
    with open(path, "rb") as file:
        # raw = file.read(max_bytes + 1)
        raw = file.read(max_bytes + 1)

    truncated = len(raw) > max_bytes
    raw = raw[:max_bytes]

    text, encoding = decode_bytes(raw, final=not truncated)
    line_break = detect_line_break(text)
    # return TextContent(text, encoding, line_break, truncated)
    return text


def split_lines(text: str) -> list[str]:
    return text.split("\n")
