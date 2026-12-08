"""مولّد تلقائياً — مكتبة flake8_requirements لـ APL.

مكتبة flake8_requirements للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flake8_requirements، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLAKE8_REQUIREMENTS_FUNCS = {
    "فلاك_8_ريكويريمينتس_تشيكير_بارس_ريكويريمينتس": "flake8_requirements.checker.parse_requirements",
    "فلاك_8_ريكويريمينتس_تشيكير_بروجيكت_2_مودوليس": "flake8_requirements.checker.project2modules",
    "فلاك_8_ريكويريمينتس_تشيكير_جوينلينيس": "flake8_requirements.checker.joinlines",
    "فلاك_8_ريكويريمينتس_تشيكير_سيتوب_فيسيتور": "flake8_requirements.checker.SetupVisitor",
    "فلاك_8_ريكويريمينتس_تشيكير_سيتوب_فيسيتور_جلب_ريكويريمينتس": "flake8_requirements.checker.SetupVisitor.get_requirements",
    "فلاك_8_ريكويريمينتس_تشيكير_سيتوب_فيسيتور_فيسيت_استدعاء": "flake8_requirements.checker.SetupVisitor.visit_Call",
    "فلاك_8_ريكويريمينتس_تشيكير_فلاك_8_تشيكير": "flake8_requirements.checker.Flake8Checker",
    "فلاك_8_ريكويريمينتس_تشيكير_فلاك_8_تشيكير_أضف_خيارات": "flake8_requirements.checker.Flake8Checker.add_options",
    "فلاك_8_ريكويريمينتس_تشيكير_فلاك_8_تشيكير_بارس_خيارات": "flake8_requirements.checker.Flake8Checker.parse_options",
    "فلاك_8_ريكويريمينتس_تشيكير_فلاك_8_تشيكير_تشيك_I900": "flake8_requirements.checker.Flake8Checker.check_I900",
    "فلاك_8_ريكويريمينتس_تشيكير_فلاك_8_تشيكير_تشيك_I901": "flake8_requirements.checker.Flake8Checker.check_I901",
    "فلاك_8_ريكويريمينتس_تشيكير_فلاك_8_تشيكير_جلب_بيبروجيكت_تومل": "flake8_requirements.checker.Flake8Checker.get_pyproject_toml",
    "فلاك_8_ريكويريمينتس_تشيكير_فلاك_8_تشيكير_جلب_بيبروجيكت_تومل_بويتري": "flake8_requirements.checker.Flake8Checker.get_pyproject_toml_poetry",
    "فلاك_8_ريكويريمينتس_تشيكير_فلاك_8_تشيكير_جلب_بيبروجيكت_تومل_بويتري_ريكويريمينتس": "flake8_requirements.checker.Flake8Checker.get_pyproject_toml_poetry_requirements",
    "فلاك_8_ريكويريمينتس_تشيكير_فلاك_8_تشيكير_جلب_بيبروجيكت_تومل_بيب_621": "flake8_requirements.checker.Flake8Checker.get_pyproject_toml_pep621",
    "فلاك_8_ريكويريمينتس_تشيكير_فلاك_8_تشيكير_جلب_بيبروجيكت_تومل_بيب_621_ريكويريمينتس": "flake8_requirements.checker.Flake8Checker.get_pyproject_toml_pep621_requirements",
    "فلاك_8_ريكويريمينتس_تشيكير_فلاك_8_تشيكير_جلب_ريكويريمينتس_تكست": "flake8_requirements.checker.Flake8Checker.get_requirements_txt",
    "فلاك_8_ريكويريمينتس_تشيكير_فلاك_8_تشيكير_جلب_سيتوب_بي": "flake8_requirements.checker.Flake8Checker.get_setup_py",
    "فلاك_8_ريكويريمينتس_تشيكير_فلاك_8_تشيكير_جلب_سيتوب_بي_ريكويريمينتس": "flake8_requirements.checker.Flake8Checker.get_setup_py_requirements",
    "فلاك_8_ريكويريمينتس_تشيكير_فلاك_8_تشيكير_جلب_سيتوب_كفج": "flake8_requirements.checker.Flake8Checker.get_setup_cfg",
    "فلاك_8_ريكويريمينتس_تشيكير_فلاك_8_تشيكير_جلب_سيتوب_كفج_ريكويريمينتس": "flake8_requirements.checker.Flake8Checker.get_setup_cfg_requirements",
    "فلاك_8_ريكويريمينتس_تشيكير_فلاك_8_تشيكير_جلب_سيتوبتولس_ديناميك_ريكويريمينتس": "flake8_requirements.checker.Flake8Checker.get_setuptools_dynamic_requirements",
    "فلاك_8_ريكويريمينتس_تشيكير_فلاك_8_تشيكير_جلب_مودس_1_ست_بارتي": "flake8_requirements.checker.Flake8Checker.get_mods_1st_party",
    "فلاك_8_ريكويريمينتس_تشيكير_فلاك_8_تشيكير_جلب_مودس_3_رد_بارتي": "flake8_requirements.checker.Flake8Checker.get_mods_3rd_party",
    "فلاك_8_ريكويريمينتس_تشيكير_فلاك_8_تشيكير_جلب_مودس_3_رد_بارتي_ريكويريمينتس": "flake8_requirements.checker.Flake8Checker.get_mods_3rd_party_requirements",
    "فلاك_8_ريكويريمينتس_تشيكير_فلاك_8_تشيكير_ديسكوفير_بروجيكت_روت_دير": "flake8_requirements.checker.Flake8Checker.discover_project_root_dir",
    "فلاك_8_ريكويريمينتس_تشيكير_فلاك_8_تشيكير_ديسكوفير_هوست_3_رد_بارتي_مودوليس": "flake8_requirements.checker.Flake8Checker.discover_host_3rd_party_modules",
    "فلاك_8_ريكويريمينتس_تشيكير_فلاك_8_تشيكير_ريسولف_ريكويريمينت": "flake8_requirements.checker.Flake8Checker.resolve_requirement",
    "فلاك_8_ريكويريمينتس_تشيكير_فلاك_8_تشيكير_شغّل": "flake8_requirements.checker.Flake8Checker.run",
    "فلاك_8_ريكويريمينتس_تشيكير_فلاك_8_تشيكير_هل_بروجيكت_سيتوب_بي": "flake8_requirements.checker.Flake8Checker.is_project_setup_py",
    "فلاك_8_ريكويريمينتس_تشيكير_فيلتيركومينتس": "flake8_requirements.checker.filtercomments",
    "فلاك_8_ريكويريمينتس_تشيكير_مودسبليت": "flake8_requirements.checker.modsplit",
    "فلاك_8_ريكويريمينتس_تشيكير_مودول_ضبط": "flake8_requirements.checker.ModuleSet",
    "فلاك_8_ريكويريمينتس_تشيكير_مودول_ضبط_أضف": "flake8_requirements.checker.ModuleSet.add",
    "فلاك_8_ريكويريمينتس_تشيكير_ميمويز": "flake8_requirements.checker.memoize",
    "فلاك_8_ريكويريمينتس_تشيكير_يمبورت_فيسيتور": "flake8_requirements.checker.ImportVisitor",
    "فلاك_8_ريكويريمينتس_تشيكير_يمبورت_فيسيتور_فيسيت_يمبورت": "flake8_requirements.checker.ImportVisitor.visit_Import",
    "فلاك_8_ريكويريمينتس_تشيكير_يمبورت_فيسيتور_فيسيت_يمبورت_فروم": "flake8_requirements.checker.ImportVisitor.visit_ImportFrom",
}

FLAKE8_REQUIREMENTS_CONSTS = {
}

IMPORT_MODULES = ['flake8_requirements', 'flake8_requirements.checker']
IMPORT_CHECK = r"(?<![\w.])(?:flake8_requirements)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLAKE8_REQUIREMENTS_HELP = [
    "# flake8_requirements - مكتبة flake8_requirements للغة APL",
]

_FLAKE8_REQUIREMENTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flake8_requirements_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLAKE8_REQUIREMENTS_CONSTS:
        return FLAKE8_REQUIREMENTS_CONSTS[word]
    if word in FLAKE8_REQUIREMENTS_FUNCS:
        return FLAKE8_REQUIREMENTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLAKE8_REQUIREMENTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLAKE8_REQUIREMENTS_TOKEN.sub(_flake8_requirements_replace, text)
