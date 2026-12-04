"""مولّد تلقائياً — مكتبة mcap_ros2_support لـ APL.

مكتبة mcap_ros2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mcap_ros2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MCAP_ROS2_SUPPORT_FUNCS = {
    "مكاب_روس_2_ديكودير_ديكودير": "mcap_ros2.decoder.Decoder",
    "مكاب_روس_2_ديكودير_ديكودير_ديكود": "mcap_ros2.decoder.Decoder.decode",
    "مكاب_روس_2_ديكودير_ديكودير_فاكتوري": "mcap_ros2.decoder.DecoderFactory",
    "مكاب_روس_2_ديكودير_ديكودير_فاكتوري_ديكودير_فور": "mcap_ros2.decoder.DecoderFactory.decoder_for",
    "مكاب_روس_2_ديكودير_مكاب_ROS_2_ديكود_خطأ": "mcap_ros2.decoder.McapROS2DecodeError",
    "مكاب_روس_2_ريدير_اقرأ_روس_2_ميساجيس": "mcap_ros2.reader.read_ros2_messages",
    "مكاب_روس_2_ريدير_مكاب_ROS_2_ميساج": "mcap_ros2.reader.McapROS2Message",
    "مكاب_روس_2_وريتير_مكاب_ROS_2_اكتب_خطأ": "mcap_ros2.writer.McapROS2WriteError",
    "مكاب_روس_2_وريتير_وريتير": "mcap_ros2.writer.Writer",
    "مكاب_روس_2_وريتير_وريتير_أضف_اتاتشمينت": "mcap_ros2.writer.Writer.add_attachment",
    "مكاب_روس_2_وريتير_وريتير_أضف_ميتاداتا": "mcap_ros2.writer.Writer.add_metadata",
    "مكاب_روس_2_وريتير_وريتير_اكتب_ميساج": "mcap_ros2.writer.Writer.write_message",
    "مكاب_روس_2_وريتير_وريتير_ريجيستير_مسجديف": "mcap_ros2.writer.Writer.register_msgdef",
    "مكاب_روس_2_وريتير_وريتير_فينيش": "mcap_ros2.writer.Writer.finish",
}

MCAP_ROS2_SUPPORT_CONSTS = {
    "مكاب_روس_2_وريتير_MCAP_ليبراري_يدينتيفير": "mcap_ros2.writer.MCAP_LIBRARY_IDENTIFIER",
}

IMPORT_MODULES = ['mcap_ros2', 'mcap_ros2.decoder', 'mcap_ros2.reader', 'mcap_ros2.writer']
IMPORT_CHECK = r"(?<![\w.])(?:mcap_ros2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MCAP_ROS2_SUPPORT_HELP = [
    "# mcap_ros2_support - مكتبة mcap_ros2 للغة APL",
]

_MCAP_ROS2_SUPPORT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mcap_ros2_support_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MCAP_ROS2_SUPPORT_CONSTS:
        return MCAP_ROS2_SUPPORT_CONSTS[word]
    if word in MCAP_ROS2_SUPPORT_FUNCS:
        return MCAP_ROS2_SUPPORT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MCAP_ROS2_SUPPORT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MCAP_ROS2_SUPPORT_TOKEN.sub(_mcap_ros2_support_replace, text)
