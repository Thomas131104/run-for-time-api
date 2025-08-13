valid_roles = ["CAST", "GUEST"]
valid_team = ["BLUE", "ORANGE"]



def validate_member_post(data : dict) -> bool:
    name = data.get("name") or None
    role = data.get("role") or None
    team = data.get("team") or None
    return name and \
        role.upper() in valid_roles and \
        team.upper() in valid_team



def validate_member_put(data: dict) -> bool:
    if "name" in data:
        name = data["name"]
        if not isinstance(name, str) or not name.strip():
            return False

    if "nickname" in data:
        nickname = data["nickname"]
        if not isinstance(nickname, str) or not nickname.strip():
            return False

    if "role" in data:
        role = data["role"]
        if role not in valid_roles:
            return False

    if "job" in data:
        job = data["job"]
        if job is not None and not isinstance(job, list):
            return False

    if "status" in data:
        status = data["status"]
        if not isinstance(status, bool):
            return False

    return True
