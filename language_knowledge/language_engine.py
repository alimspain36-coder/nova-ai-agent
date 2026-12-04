
from .conversation import NOVA_CONVERSATION_RULES
from .hindi_basic import HINDI_BASIC
from .hindi_advanced import HINDI_ADVANCED
from .english_basic import ENGLISH_BASIC
from .english_advanced import ENGLISH_ADVANCED
from .urdu_basic import URDU_BASIC
from .urdu_advanced import URDU_ADVANCED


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

    return "\n\n".join(instructions)
  
