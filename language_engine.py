
from .conversation import NOVA_CONVERSATION_RULES
from .hindi_basic import HINDI_BASIC

try:
    from .hindi_advanced import HINDI_ADVANCED
except ImportError:
    HINDI_ADVANCED = ""

try:
    from .english_basic import ENGLISH_BASIC
except ImportError:
    ENGLISH_BASIC = ""

try:
    from .english_advanced import ENGLISH_ADVANCED
except ImportError:
    ENGLISH_ADVANCED = ""

try:
    from .urdu_basic import URDU_BASIC
except ImportError:
    URDU_BASIC = ""

try:
    from .urdu_advanced import URDU_ADVANCED
except ImportError:
    URDU_ADVANCED = ""


def get_language_instructions():
    instructions = [
        NOVA_CONVERSATION_RULES,
        HINDI_BASIC,
        HINDI_ADVANCED,
        ENGLISH_BASIC,
        ENGLISH_ADVANCED,
        URDU_BASIC,
        URDU_ADVANCED,
    ]

    return "\n\n".join(
        item for item in instructions if item
    )
  
