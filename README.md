# مكتبة ics للغة APL

ملفات التقويم. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ics`.

## التثبيت

```
عمار مكتبة تحميل ics
```

أو من داخل مشروعك:

```apl
استورد ics
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ics`، فلازم تكون متسطبة:

```
pip install ics
```

## الكلمات اللي بتضيفها

**89 عنصراً عربياً** (الدوال: 89، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `أي_سي_إس_اتيندي_اتيندي` | `ics.attendee.Attendee` | دالة |
| `أي_سي_إس_اتيندي_بيرسون` | `ics.attendee.Person` | دالة |
| `أي_سي_إس_اتيندي_بيرسون_بارس` | `ics.attendee.Person.parse` | دالة |
| `أي_سي_إس_اتيندي_بيرسون_بوبولات` | `ics.attendee.Person.populate` | دالة |
| `أي_سي_إس_اتيندي_بيرسون_سيرياليز` | `ics.attendee.Person.serialize` | دالة |
| `أي_سي_إس_اتيندي_ورجانيزير` | `ics.attendee.Organizer` | دالة |
| `أي_سي_إس_الارم_أساس_أساس_الارم` | `ics.alarm.base.BaseAlarm` | دالة |
| `أي_سي_إس_الارم_أساس_أساس_الارم_كلون` | `ics.alarm.base.BaseAlarm.clone` | دالة |
| `أي_سي_إس_الارم_اوديو_اوديو_الارم` | `ics.alarm.audio.AudioAlarm` | دالة |
| `أي_سي_إس_الارم_ديسبلي_ديسبلي_الارم` | `ics.alarm.display.DisplayAlarm` | دالة |
| `أي_سي_إس_الارم_كوستوم_كوستوم_الارم` | `ics.alarm.custom.CustomAlarm` | دالة |
| `أي_سي_إس_الارم_لاشيء_لاشيء_الارم` | `ics.alarm.none.NoneAlarm` | دالة |
| `أي_سي_إس_الارم_وتيلس_جلب_نوع_فروم_اكتيون` | `ics.alarm.utils.get_type_from_action` | دالة |
| `أي_سي_إس_الارم_وتيلس_جلب_نوع_فروم_كونتينير` | `ics.alarm.utils.get_type_from_container` | دالة |
| `أي_سي_إس_الارم_يميل_يميل_الارم` | `ics.alarm.email.EmailAlarm` | دالة |
| `أي_سي_إس_تودو_تودو` | `ics.todo.Todo` | دالة |
| `أي_سي_إس_تودو_تودو_كلون` | `ics.todo.Todo.clone` | دالة |
| `أي_سي_إس_تولس_ستريفتمل` | `ics.tools.striphtml` | دالة |
| `أي_سي_إس_تولس_فاليدات` | `ics.tools.validate` | دالة |
| `أي_سي_إس_تيميلين_تيميلين` | `ics.timeline.Timeline` | دالة |
| `أي_سي_إس_تيميلين_تيميلين_بدء_بعد` | `ics.timeline.Timeline.start_after` | دالة |
| `أي_سي_إس_تيميلين_تيميلين_تودي` | `ics.timeline.Timeline.today` | دالة |
| `أي_سي_إس_تيميلين_تيميلين_عند` | `ics.timeline.Timeline.at` | دالة |
| `أي_سي_إس_تيميلين_تيميلين_عند_2` | `ics.timeline.Timeline.on` | دالة |
| `أي_سي_إس_تيميلين_تيميلين_نو` | `ics.timeline.Timeline.now` | دالة |
| `أي_سي_إس_تيميلين_تيميلين_وفيرلابينج` | `ics.timeline.Timeline.overlapping` | دالة |
| `أي_سي_إس_تيميلين_تيميلين_ينكلوديد` | `ics.timeline.Timeline.included` | دالة |
| `أي_سي_إس_جرامار_بارس_أسطر_إلى_كونتينير` | `ics.grammar.parse.lines_to_container` | دالة |
| `أي_سي_إس_جرامار_بارس_بارس` | `ics.grammar.parse.parse` | دالة |
| `أي_سي_إس_جرامار_بارس_بارس_خطأ` | `ics.grammar.parse.ParseError` | دالة |
| `أي_سي_إس_جرامار_بارس_توكينيز_سطر` | `ics.grammar.parse.tokenize_line` | دالة |
| `أي_سي_إس_جرامار_بارس_كاليندار_نص_إلى_كونتينيرس` | `ics.grammar.parse.calendar_string_to_containers` | دالة |
| `أي_سي_إس_جرامار_بارس_كونتينت_سطر` | `ics.grammar.parse.ContentLine` | دالة |
| `أي_سي_إس_جرامار_بارس_كونتينت_سطر_بارس` | `ics.grammar.parse.ContentLine.parse` | دالة |
| `أي_سي_إس_جرامار_بارس_كونتينت_سطر_كلون` | `ics.grammar.parse.ContentLine.clone` | دالة |
| `أي_سي_إس_جرامار_بارس_كونتينير` | `ics.grammar.parse.Container` | دالة |
| `أي_سي_إس_جرامار_بارس_كونتينير_بارس` | `ics.grammar.parse.Container.parse` | دالة |
| `أي_سي_إس_جرامار_بارس_كونتينير_كلون` | `ics.grammar.parse.Container.clone` | دالة |
| `أي_سي_إس_جرامار_بارس_نص_إلى_كونتينت_أسطر` | `ics.grammar.parse.string_to_content_lines` | دالة |
| `أي_سي_إس_جرامار_بارس_نص_إلى_كونتينير` | `ics.grammar.parse.string_to_container` | دالة |
| `أي_سي_إس_جرامار_بارس_ونفولد_أسطر` | `ics.grammar.parse.unfold_lines` | دالة |
| `أي_سي_إس_جرامار_كونتينتلين_كونتينتلين_بارسير` | `ics.grammar.contentline.contentlineParser` | دالة |
| `أي_سي_إس_جرامار_كونتينتلين_كونتينتلين_بوفير` | `ics.grammar.contentline.contentlineBuffer` | دالة |
| `أي_سي_إس_جرامار_كونتينتلين_كونتينتلين_سيمانتيكس` | `ics.grammar.contentline.contentlineSemantics` | دالة |
| `أي_سي_إس_جرامار_كونتينتلين_كونتينتلين_سيمانتيكس_QSAFE_CHAR_STAR` | `ics.grammar.contentline.contentlineSemantics.QSAFE_CHAR_STAR` | دالة |
| `أي_سي_إس_جرامار_كونتينتلين_كونتينتلين_سيمانتيكس_SAFE_CHAR_STAR` | `ics.grammar.contentline.contentlineSemantics.SAFE_CHAR_STAR` | دالة |
| `أي_سي_إس_جرامار_كونتينتلين_كونتينتلين_سيمانتيكس_VALUE_CHAR_STAR` | `ics.grammar.contentline.contentlineSemantics.VALUE_CHAR_STAR` | دالة |
| `أي_سي_إس_جرامار_كونتينتلين_كونتينتلين_سيمانتيكس_الفاديجيت_MINUS_PLUS` | `ics.grammar.contentline.contentlineSemantics.ALPHADIGIT_MINUS_PLUS` | دالة |
| `أي_سي_إس_جرامار_كونتينتلين_كونتينتلين_سيمانتيكس_بارام` | `ics.grammar.contentline.contentlineSemantics.param` | دالة |
| `أي_سي_إس_جرامار_كونتينتلين_كونتينتلين_سيمانتيكس_بارام_قيمة` | `ics.grammar.contentline.contentlineSemantics.param_value` | دالة |
| `أي_سي_إس_جرامار_كونتينتلين_كونتينتلين_سيمانتيكس_بدء` | `ics.grammar.contentline.contentlineSemantics.start` | دالة |
| `أي_سي_إس_جرامار_كونتينتلين_كونتينتلين_سيمانتيكس_دكوت` | `ics.grammar.contentline.contentlineSemantics.DQUOTE` | دالة |
| `أي_سي_إس_جرامار_كونتينتلين_كونتينتلين_سيمانتيكس_فول` | `ics.grammar.contentline.contentlineSemantics.full` | دالة |
| `أي_سي_إس_جرامار_كونتينتلين_كونتينتلين_سيمانتيكس_كونتينتلين` | `ics.grammar.contentline.contentlineSemantics.contentline` | دالة |
| `أي_سي_إس_جرامار_كونتينتلين_مين` | `ics.grammar.contentline.main` | دالة |
| `أي_سي_إس_كومبونينت_كومبونينت` | `ics.component.Component` | دالة |
| `أي_سي_إس_كومبونينت_كومبونينت_سيرياليز` | `ics.component.Component.serialize` | دالة |
| `أي_سي_إس_كومبونينت_كومبونينت_سيرياليز_تكرار` | `ics.component.Component.serialize_iter` | دالة |
| `أي_سي_إس_كومبونينت_يكستراكتور` | `ics.component.Extractor` | دالة |
| `أي_سي_إس_وتيلس_احذف_تسلسل` | `ics.utils.remove_sequence` | دالة |
| `أي_سي_إس_وتيلس_احذف_كس` | `ics.utils.remove_x` | دالة |
| `أي_سي_إس_وتيلس_ارو_إلى_يسو` | `ics.utils.arrow_to_iso` | دالة |
| `أي_سي_إس_وتيلس_ارو_تاريخ_إلى_يسو` | `ics.utils.arrow_date_to_iso` | دالة |
| `أي_سي_إس_وتيلس_ارو_جلب` | `ics.utils.arrow_get` | دالة |
| `أي_سي_إس_وتيلس_بارس_دوراتيون` | `ics.utils.parse_duration` | دالة |
| `أي_سي_إس_وتيلس_جلب_أسطر` | `ics.utils.get_lines` | دالة |
| `أي_سي_إس_وتيلس_جلب_ارو` | `ics.utils.get_arrow` | دالة |
| `أي_سي_إس_وتيلس_فرق_زمني_إلى_دوراتيون` | `ics.utils.timedelta_to_duration` | دالة |
| `أي_سي_إس_وتيلس_ونيسكاب_نص` | `ics.utils.unescape_string` | دالة |
| `أي_سي_إس_وتيلس_ويد_جين` | `ics.utils.uid_gen` | دالة |
| `أي_سي_إس_وتيلس_يسكاب_نص` | `ics.utils.escape_string` | دالة |
| `أي_سي_إس_وتيلس_يسو_إلى_ارو` | `ics.utils.iso_to_arrow` | دالة |
| `أي_سي_إس_وتيلس_يسو_بريسيسيون` | `ics.utils.iso_precision` | دالة |
| `أي_سي_إس_يفينت_جيو` | `ics.event.Geo` | دالة |
| `أي_سي_إس_يفينت_يفينت` | `ics.event.Event` | دالة |
| `أي_سي_إس_يفينت_يفينت_أضف_اتيندي` | `ics.event.Event.add_attendee` | دالة |
| `أي_سي_إس_يفينت_يفينت_اربط` | `ics.event.Event.join` | دالة |
| `أي_سي_إس_يفينت_يفينت_ستارتس_ويثين` | `ics.event.Event.starts_within` | دالة |
| `أي_سي_إس_يفينت_يفينت_كلون` | `ics.event.Event.clone` | دالة |
| `أي_سي_إس_يفينت_يفينت_ماك_كل_يوم` | `ics.event.Event.make_all_day` | دالة |
| `أي_سي_إس_يفينت_يفينت_نهاية_ويثين` | `ics.event.Event.ends_within` | دالة |
| `أي_سي_إس_يفينت_يفينت_وقت_يكوالس` | `ics.event.Event.time_equals` | دالة |
| `أي_سي_إس_يفينت_يفينت_يس_ينكلوديد_ين` | `ics.event.Event.is_included_in` | دالة |
| `أي_سي_إس_يفينت_يفينت_يملك_نهاية` | `ics.event.Event.has_end` | دالة |
| `أي_سي_إس_يفينت_يفينت_ينتيرسيكتس` | `ics.event.Event.intersects` | دالة |
| `أي_سي_إس_يفينت_يفينت_ينكلوديس` | `ics.event.Event.includes` | دالة |
| `أي_سي_إس_يكاليندار_كاليندار` | `ics.icalendar.Calendar` | دالة |
| `أي_سي_إس_يكاليندار_كاليندار_بارس_مولتيبل` | `ics.icalendar.Calendar.parse_multiple` | دالة |
| `أي_سي_إس_يكاليندار_كاليندار_كلون` | `ics.icalendar.Calendar.clone` | دالة |
