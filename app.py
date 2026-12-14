def issue_session(scope):
    with SESSIONS_LOCK:
        token = secrets.token_hex(16)
        SESSIONS.setdefault(scope, set()).add(token)
        return token


def check_auth(scope):
    key = request.headers.get("X-Auth", "")
    if not key:
        return False
    if key == ADMIN_PASSWORD:
        return True
    with SESSIONS_LOCK:
        if key in SESSIONS.get("admin", set()):
            return True
        if key in SESSIONS.get(scope, set()):
            return True
    return False


def check_any_auth():
    key = request.headers.get("X-Auth", "")
    if not key:
        return False
    if key == ADMIN_PASSWORD:
        return True
    with SESSIONS_LOCK:
        for bucket in SESSIONS.values():
            if key in bucket:
                return True
    return False
