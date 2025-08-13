import unicodedata
import re



def normalize_nickname(nickname: str) -> str:
    if nickname is None:
        return ""

    # Viết hoa
    nickname = nickname.upper()
    
    # Loại bỏ dấu tiếng Việt (unicode)
    nickname = unicodedata.normalize('NFD', nickname)
    nickname = ''.join(ch for ch in nickname if unicodedata.category(ch) != 'Mn')
    
    # Loại bỏ dấu cách (space)
    nickname = re.sub(r'\s+', '', nickname)
    
    return nickname