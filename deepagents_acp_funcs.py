"""مولّد تلقائياً — مكتبة deepagents_acp لـ APL.

مكتبة deepagents_acp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية deepagents_acp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DEEPAGENTS_ACP_FUNCS = {
    "ديباجينتس_اكب_سيرفير_اجينت_سيرفير_ACP": "deepagents_acp.server.AgentServerACP",
    "ديباجينتس_اكب_سيرفير_اجينت_سيرفير_ACP_برومبت": "deepagents_acp.server.AgentServerACP.prompt",
    "ديباجينتس_اكب_سيرفير_اجينت_سيرفير_ACP_جديد_سيسيون": "deepagents_acp.server.AgentServerACP.new_session",
    "ديباجينتس_اكب_سيرفير_اجينت_سيرفير_ACP_حمّل_سيسيون": "deepagents_acp.server.AgentServerACP.load_session",
    "ديباجينتس_اكب_سيرفير_اجينت_سيرفير_ACP_ضبط_إعداد_خيار": "deepagents_acp.server.AgentServerACP.set_config_option",
    "ديباجينتس_اكب_سيرفير_اجينت_سيرفير_ACP_ضبط_سيسيون_نمط": "deepagents_acp.server.AgentServerACP.set_session_mode",
    "ديباجينتس_اكب_سيرفير_اجينت_سيرفير_ACP_عند_كونيكت": "deepagents_acp.server.AgentServerACP.on_connect",
    "ديباجينتس_اكب_سيرفير_اجينت_سيرفير_ACP_كانسيل": "deepagents_acp.server.AgentServerACP.cancel",
    "ديباجينتس_اكب_سيرفير_اجينت_سيرفير_ACP_ينيتياليز": "deepagents_acp.server.AgentServerACP.initialize",
    "ديباجينتس_اكب_سيرفير_اجينت_سيسيون_كونتيكست": "deepagents_acp.server.AgentSessionContext",
    "ديباجينتس_اكب_وتيلس_ترونكات_يكسيكوت_كوماند_فور_ديسبلي": "deepagents_acp.utils.truncate_execute_command_for_display",
    "ديباجينتس_اكب_وتيلس_فورمات_يكسيكوت_نتيجة": "deepagents_acp.utils.format_execute_result",
    "ديباجينتس_اكب_وتيلس_كونفيرت_اوديو_بلوك_إلى_كونتينت_بلوكس": "deepagents_acp.utils.convert_audio_block_to_content_blocks",
    "ديباجينتس_اكب_وتيلس_كونفيرت_ريساورك_بلوك_إلى_كونتينت_بلوكس": "deepagents_acp.utils.convert_resource_block_to_content_blocks",
    "ديباجينتس_اكب_وتيلس_كونفيرت_نص_بلوك_إلى_كونتينت_بلوكس": "deepagents_acp.utils.convert_text_block_to_content_blocks",
    "ديباجينتس_اكب_وتيلس_كونفيرت_يماج_بلوك_إلى_كونتينت_بلوكس": "deepagents_acp.utils.convert_image_block_to_content_blocks",
    "ديباجينتس_اكب_وتيلس_كونفيرت_يمبيديد_ريساورك_بلوك_إلى_كونتينت_بلوكس": "deepagents_acp.utils.convert_embedded_resource_block_to_content_blocks",
    "ديباجينتس_اكب_وتيلس_يحتوي_دانجيراوس_باتيرنس": "deepagents_acp.utils.contains_dangerous_patterns",
    "ديباجينتس_اكب_وتيلس_يكستراكت_كوماند_أنواع": "deepagents_acp.utils.extract_command_types",
}

DEEPAGENTS_ACP_CONSTS = {
    "ديباجينتس_اكب_سيرفير_TYPE_تشيكينج": "deepagents_acp.server.TYPE_CHECKING",
    "ديباجينتس_اكب_وتيلس_TYPE_تشيكينج": "deepagents_acp.utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['deepagents_acp', 'deepagents_acp.server', 'deepagents_acp.utils']
IMPORT_CHECK = r"(?<![\w.])(?:deepagents_acp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DEEPAGENTS_ACP_HELP = [
    "# deepagents_acp - مكتبة deepagents_acp للغة APL",
]

_DEEPAGENTS_ACP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _deepagents_acp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DEEPAGENTS_ACP_CONSTS:
        return DEEPAGENTS_ACP_CONSTS[word]
    if word in DEEPAGENTS_ACP_FUNCS:
        return DEEPAGENTS_ACP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DEEPAGENTS_ACP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DEEPAGENTS_ACP_TOKEN.sub(_deepagents_acp_replace, text)
