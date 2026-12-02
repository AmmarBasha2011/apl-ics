"""مولّد تلقائياً — مكتبة ics لـ APL.

ملفات التقويم.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ics، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ICS_FUNCS = {
    "أي_سي_إس_اتيندي_اتيندي": "ics.attendee.Attendee",
    "أي_سي_إس_اتيندي_بيرسون": "ics.attendee.Person",
    "أي_سي_إس_اتيندي_بيرسون_بارس": "ics.attendee.Person.parse",
    "أي_سي_إس_اتيندي_بيرسون_بوبولات": "ics.attendee.Person.populate",
    "أي_سي_إس_اتيندي_بيرسون_سيرياليز": "ics.attendee.Person.serialize",
    "أي_سي_إس_اتيندي_ورجانيزير": "ics.attendee.Organizer",
    "أي_سي_إس_الارم_أساس_أساس_الارم": "ics.alarm.base.BaseAlarm",
    "أي_سي_إس_الارم_أساس_أساس_الارم_كلون": "ics.alarm.base.BaseAlarm.clone",
    "أي_سي_إس_الارم_اوديو_اوديو_الارم": "ics.alarm.audio.AudioAlarm",
    "أي_سي_إس_الارم_ديسبلي_ديسبلي_الارم": "ics.alarm.display.DisplayAlarm",
    "أي_سي_إس_الارم_كوستوم_كوستوم_الارم": "ics.alarm.custom.CustomAlarm",
    "أي_سي_إس_الارم_لاشيء_لاشيء_الارم": "ics.alarm.none.NoneAlarm",
    "أي_سي_إس_الارم_وتيلس_جلب_نوع_فروم_اكتيون": "ics.alarm.utils.get_type_from_action",
    "أي_سي_إس_الارم_وتيلس_جلب_نوع_فروم_كونتينير": "ics.alarm.utils.get_type_from_container",
    "أي_سي_إس_الارم_يميل_يميل_الارم": "ics.alarm.email.EmailAlarm",
    "أي_سي_إس_تودو_تودو": "ics.todo.Todo",
    "أي_سي_إس_تودو_تودو_كلون": "ics.todo.Todo.clone",
    "أي_سي_إس_تولس_ستريفتمل": "ics.tools.striphtml",
    "أي_سي_إس_تولس_فاليدات": "ics.tools.validate",
    "أي_سي_إس_تيميلين_تيميلين": "ics.timeline.Timeline",
    "أي_سي_إس_تيميلين_تيميلين_بدء_بعد": "ics.timeline.Timeline.start_after",
    "أي_سي_إس_تيميلين_تيميلين_تودي": "ics.timeline.Timeline.today",
    "أي_سي_إس_تيميلين_تيميلين_عند": "ics.timeline.Timeline.at",
    "أي_سي_إس_تيميلين_تيميلين_عند_2": "ics.timeline.Timeline.on",
    "أي_سي_إس_تيميلين_تيميلين_نو": "ics.timeline.Timeline.now",
    "أي_سي_إس_تيميلين_تيميلين_وفيرلابينج": "ics.timeline.Timeline.overlapping",
    "أي_سي_إس_تيميلين_تيميلين_ينكلوديد": "ics.timeline.Timeline.included",
    "أي_سي_إس_جرامار_بارس_أسطر_إلى_كونتينير": "ics.grammar.parse.lines_to_container",
    "أي_سي_إس_جرامار_بارس_بارس": "ics.grammar.parse.parse",
    "أي_سي_إس_جرامار_بارس_بارس_خطأ": "ics.grammar.parse.ParseError",
    "أي_سي_إس_جرامار_بارس_توكينيز_سطر": "ics.grammar.parse.tokenize_line",
    "أي_سي_إس_جرامار_بارس_كاليندار_نص_إلى_كونتينيرس": "ics.grammar.parse.calendar_string_to_containers",
    "أي_سي_إس_جرامار_بارس_كونتينت_سطر": "ics.grammar.parse.ContentLine",
    "أي_سي_إس_جرامار_بارس_كونتينت_سطر_بارس": "ics.grammar.parse.ContentLine.parse",
    "أي_سي_إس_جرامار_بارس_كونتينت_سطر_كلون": "ics.grammar.parse.ContentLine.clone",
    "أي_سي_إس_جرامار_بارس_كونتينير": "ics.grammar.parse.Container",
    "أي_سي_إس_جرامار_بارس_كونتينير_بارس": "ics.grammar.parse.Container.parse",
    "أي_سي_إس_جرامار_بارس_كونتينير_كلون": "ics.grammar.parse.Container.clone",
    "أي_سي_إس_جرامار_بارس_نص_إلى_كونتينت_أسطر": "ics.grammar.parse.string_to_content_lines",
    "أي_سي_إس_جرامار_بارس_نص_إلى_كونتينير": "ics.grammar.parse.string_to_container",
    "أي_سي_إس_جرامار_بارس_ونفولد_أسطر": "ics.grammar.parse.unfold_lines",
    "أي_سي_إس_جرامار_كونتينتلين_كونتينتلين_بارسير": "ics.grammar.contentline.contentlineParser",
    "أي_سي_إس_جرامار_كونتينتلين_كونتينتلين_بوفير": "ics.grammar.contentline.contentlineBuffer",
    "أي_سي_إس_جرامار_كونتينتلين_كونتينتلين_سيمانتيكس": "ics.grammar.contentline.contentlineSemantics",
    "أي_سي_إس_جرامار_كونتينتلين_كونتينتلين_سيمانتيكس_QSAFE_CHAR_STAR": "ics.grammar.contentline.contentlineSemantics.QSAFE_CHAR_STAR",
    "أي_سي_إس_جرامار_كونتينتلين_كونتينتلين_سيمانتيكس_SAFE_CHAR_STAR": "ics.grammar.contentline.contentlineSemantics.SAFE_CHAR_STAR",
    "أي_سي_إس_جرامار_كونتينتلين_كونتينتلين_سيمانتيكس_VALUE_CHAR_STAR": "ics.grammar.contentline.contentlineSemantics.VALUE_CHAR_STAR",
    "أي_سي_إس_جرامار_كونتينتلين_كونتينتلين_سيمانتيكس_الفاديجيت_MINUS_PLUS": "ics.grammar.contentline.contentlineSemantics.ALPHADIGIT_MINUS_PLUS",
    "أي_سي_إس_جرامار_كونتينتلين_كونتينتلين_سيمانتيكس_بارام": "ics.grammar.contentline.contentlineSemantics.param",
    "أي_سي_إس_جرامار_كونتينتلين_كونتينتلين_سيمانتيكس_بارام_قيمة": "ics.grammar.contentline.contentlineSemantics.param_value",
    "أي_سي_إس_جرامار_كونتينتلين_كونتينتلين_سيمانتيكس_بدء": "ics.grammar.contentline.contentlineSemantics.start",
    "أي_سي_إس_جرامار_كونتينتلين_كونتينتلين_سيمانتيكس_دكوت": "ics.grammar.contentline.contentlineSemantics.DQUOTE",
    "أي_سي_إس_جرامار_كونتينتلين_كونتينتلين_سيمانتيكس_فول": "ics.grammar.contentline.contentlineSemantics.full",
    "أي_سي_إس_جرامار_كونتينتلين_كونتينتلين_سيمانتيكس_كونتينتلين": "ics.grammar.contentline.contentlineSemantics.contentline",
    "أي_سي_إس_جرامار_كونتينتلين_مين": "ics.grammar.contentline.main",
    "أي_سي_إس_كومبونينت_كومبونينت": "ics.component.Component",
    "أي_سي_إس_كومبونينت_كومبونينت_سيرياليز": "ics.component.Component.serialize",
    "أي_سي_إس_كومبونينت_كومبونينت_سيرياليز_تكرار": "ics.component.Component.serialize_iter",
    "أي_سي_إس_كومبونينت_يكستراكتور": "ics.component.Extractor",
    "أي_سي_إس_وتيلس_احذف_تسلسل": "ics.utils.remove_sequence",
    "أي_سي_إس_وتيلس_احذف_كس": "ics.utils.remove_x",
    "أي_سي_إس_وتيلس_ارو_إلى_يسو": "ics.utils.arrow_to_iso",
    "أي_سي_إس_وتيلس_ارو_تاريخ_إلى_يسو": "ics.utils.arrow_date_to_iso",
    "أي_سي_إس_وتيلس_ارو_جلب": "ics.utils.arrow_get",
    "أي_سي_إس_وتيلس_بارس_دوراتيون": "ics.utils.parse_duration",
    "أي_سي_إس_وتيلس_جلب_أسطر": "ics.utils.get_lines",
    "أي_سي_إس_وتيلس_جلب_ارو": "ics.utils.get_arrow",
    "أي_سي_إس_وتيلس_فرق_زمني_إلى_دوراتيون": "ics.utils.timedelta_to_duration",
    "أي_سي_إس_وتيلس_ونيسكاب_نص": "ics.utils.unescape_string",
    "أي_سي_إس_وتيلس_ويد_جين": "ics.utils.uid_gen",
    "أي_سي_إس_وتيلس_يسكاب_نص": "ics.utils.escape_string",
    "أي_سي_إس_وتيلس_يسو_إلى_ارو": "ics.utils.iso_to_arrow",
    "أي_سي_إس_وتيلس_يسو_بريسيسيون": "ics.utils.iso_precision",
    "أي_سي_إس_يفينت_جيو": "ics.event.Geo",
    "أي_سي_إس_يفينت_يفينت": "ics.event.Event",
    "أي_سي_إس_يفينت_يفينت_أضف_اتيندي": "ics.event.Event.add_attendee",
    "أي_سي_إس_يفينت_يفينت_اربط": "ics.event.Event.join",
    "أي_سي_إس_يفينت_يفينت_ستارتس_ويثين": "ics.event.Event.starts_within",
    "أي_سي_إس_يفينت_يفينت_كلون": "ics.event.Event.clone",
    "أي_سي_إس_يفينت_يفينت_ماك_كل_يوم": "ics.event.Event.make_all_day",
    "أي_سي_إس_يفينت_يفينت_نهاية_ويثين": "ics.event.Event.ends_within",
    "أي_سي_إس_يفينت_يفينت_وقت_يكوالس": "ics.event.Event.time_equals",
    "أي_سي_إس_يفينت_يفينت_يس_ينكلوديد_ين": "ics.event.Event.is_included_in",
    "أي_سي_إس_يفينت_يفينت_يملك_نهاية": "ics.event.Event.has_end",
    "أي_سي_إس_يفينت_يفينت_ينتيرسيكتس": "ics.event.Event.intersects",
    "أي_سي_إس_يفينت_يفينت_ينكلوديس": "ics.event.Event.includes",
    "أي_سي_إس_يكاليندار_كاليندار": "ics.icalendar.Calendar",
    "أي_سي_إس_يكاليندار_كاليندار_بارس_مولتيبل": "ics.icalendar.Calendar.parse_multiple",
    "أي_سي_إس_يكاليندار_كاليندار_كلون": "ics.icalendar.Calendar.clone",
}

ICS_CONSTS = {
}

IMPORT_MODULES = ['ics', 'ics.alarm.audio', 'ics.alarm.base', 'ics.alarm.custom', 'ics.alarm.display', 'ics.alarm.email', 'ics.alarm.none', 'ics.alarm.utils', 'ics.attendee', 'ics.component', 'ics.event', 'ics.grammar.contentline', 'ics.grammar.parse', 'ics.icalendar', 'ics.timeline', 'ics.todo', 'ics.tools', 'ics.utils']
IMPORT_CHECK = r"(?<![\w.])(?:ics)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ICS_HELP = [
    "# ics - ملفات التقويم",
]

_ICS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ics_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ICS_CONSTS:
        return ICS_CONSTS[word]
    if word in ICS_FUNCS:
        return ICS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ICS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ICS_TOKEN.sub(_ics_replace, text)
