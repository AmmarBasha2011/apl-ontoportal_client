"""مولّد تلقائياً — مكتبة ontoportal_client لـ APL.

مكتبة ontoportal_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ontoportal_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ONTOPORTAL_CLIENT_FUNCS = {
    "ونتوبورتال_كلينت_ابي_SIFR_بيو_بورتال_كلينت": "ontoportal_client.api.SIFRBioPortalClient",
    "ونتوبورتال_كلينت_ابي_اجرو_بورتال_كلينت": "ontoportal_client.api.AgroPortalClient",
    "ونتوبورتال_كلينت_ابي_بريكونفيجوريد_ونتو_بورتال_كلينت": "ontoportal_client.api.PreconfiguredOntoPortalClient",
    "ونتوبورتال_كلينت_ابي_بيو_بورتال_كلينت": "ontoportal_client.api.BioPortalClient",
    "ونتوبورتال_كلينت_ابي_بيو_ديف_بورتال": "ontoportal_client.api.BioDivPortal",
    "ونتوبورتال_كلينت_ابي_تيتشنو_بورتال": "ontoportal_client.api.TechnoPortal",
    "ونتوبورتال_كلينت_ابي_سوسيو_بورتال": "ontoportal_client.api.SocioPortal",
    "ونتوبورتال_كلينت_ابي_لوف_بورتال": "ontoportal_client.api.LovPortal",
    "ونتوبورتال_كلينت_ابي_مات_بورتال_كلينت": "ontoportal_client.api.MatPortalClient",
    "ونتوبورتال_كلينت_ابي_ميد_بورتال_كلينت": "ontoportal_client.api.MedPortalClient",
    "ونتوبورتال_كلينت_ابي_ونتو_بورتال_كلينت": "ontoportal_client.api.OntoPortalClient",
    "ونتوبورتال_كلينت_ابي_ونتو_بورتال_كلينت_انوتات": "ontoportal_client.api.OntoPortalClient.annotate",
    "ونتوبورتال_كلينت_ابي_ونتو_بورتال_كلينت_جلب_انسيستورس": "ontoportal_client.api.OntoPortalClient.get_ancestors",
    "ونتوبورتال_كلينت_ابي_ونتو_بورتال_كلينت_جلب_جسون": "ontoportal_client.api.OntoPortalClient.get_json",
    "ونتوبورتال_كلينت_ابي_ونتو_بورتال_كلينت_جلب_ريسبونس": "ontoportal_client.api.OntoPortalClient.get_response",
    "ونتوبورتال_كلينت_ابي_ونتو_بورتال_كلينت_جلب_لاتيست_سوبميسيون": "ontoportal_client.api.OntoPortalClient.get_latest_submission",
    "ونتوبورتال_كلينت_ابي_ونتو_بورتال_كلينت_جلب_مابينجس": "ontoportal_client.api.OntoPortalClient.get_mappings",
    "ونتوبورتال_كلينت_ابي_ونتو_بورتال_كلينت_جلب_ونتولوجي_فيرسيونس": "ontoportal_client.api.OntoPortalClient.get_ontology_versions",
    "ونتوبورتال_كلينت_ابي_ونتو_بورتال_كلينت_جلب_ونتولوجيس": "ontoportal_client.api.OntoPortalClient.get_ontologies",
    "ونتوبورتال_كلينت_ابي_ونتو_بورتال_كلينت_سيرتش": "ontoportal_client.api.OntoPortalClient.search",
    "ونتوبورتال_كلينت_ابي_ونتو_بورتال_كلينت_سيرتش_باجيناتيد": "ontoportal_client.api.OntoPortalClient.search_paginated",
    "ونتوبورتال_كلينت_ابي_ونتوبورتال_استرو_كلينت": "ontoportal_client.api.OntoportalAstroClient",
    "ونتوبورتال_كلينت_ابي_يرث_بورتال": "ontoportal_client.api.EarthPortal",
    "ونتوبورتال_كلينت_ابي_يكو_بورتال_كلينت": "ontoportal_client.api.EcoPortalClient",
    "ونتوبورتال_كلينت_ابي_يندوستري_بورتال_كلينت": "ontoportal_client.api.IndustryPortalClient",
    "ونتوبورتال_كلينت_فيرسيون_جلب_جيت_هاش": "ontoportal_client.version.get_git_hash",
    "ونتوبورتال_كلينت_فيرسيون_جلب_فيرسيون": "ontoportal_client.version.get_version",
}

ONTOPORTAL_CLIENT_CONSTS = {
    "ونتوبورتال_كلينت_ابي_افتراضي_مهلة": "ontoportal_client.api.DEFAULT_TIMEOUT",
    "ونتوبورتال_كلينت_فيرسيون_فيرسيون": "ontoportal_client.version.VERSION",
    "ونتوبورتال_كلينت_كونستانتس_SIFR_بيوبورتال_BASE_URL": "ontoportal_client.constants.SIFR_BIOPORTAL_BASE_URL",
    "ونتوبورتال_كلينت_كونستانتس_اجروبورتال_BASE_URL": "ontoportal_client.constants.AGROPORTAL_BASE_URL",
    "ونتوبورتال_كلينت_كونستانتس_بيوبورتال_BASE_URL": "ontoportal_client.constants.BIOPORTAL_BASE_URL",
    "ونتوبورتال_كلينت_كونستانتس_بيوديفبورتال_BASE_URL": "ontoportal_client.constants.BIODIVPORTAL_BASE_URL",
    "ونتوبورتال_كلينت_كونستانتس_تيتشنوبورتال_BASE_URL": "ontoportal_client.constants.TECHNOPORTAL_BASE_URL",
    "ونتوبورتال_كلينت_كونستانتس_سوسيوبورتال_BASE_URL": "ontoportal_client.constants.SOCIOPORTAL_BASE_URL",
    "ونتوبورتال_كلينت_كونستانتس_لوفبورتال_BASE_URL": "ontoportal_client.constants.LOVPORTAL_BASE_URL",
    "ونتوبورتال_كلينت_كونستانتس_ماتبورتال_BASE_URL": "ontoportal_client.constants.MATPORTAL_BASE_URL",
    "ونتوبورتال_كلينت_كونستانتس_ميدبورتال_BASE_URL": "ontoportal_client.constants.MEDPORTAL_BASE_URL",
    "ونتوبورتال_كلينت_كونستانتس_ونتوبورتال_ASTRO_BASE_URL": "ontoportal_client.constants.ONTOPORTAL_ASTRO_BASE_URL",
    "ونتوبورتال_كلينت_كونستانتس_يرثبورتال_BASE_URL": "ontoportal_client.constants.EARTHPORTAL_BASE_URL",
    "ونتوبورتال_كلينت_كونستانتس_يكوبورتال_BASE_URL": "ontoportal_client.constants.ECOPORTAL_BASE_URL",
    "ونتوبورتال_كلينت_كونستانتس_يندوستريبورتال_BASE_URL": "ontoportal_client.constants.INDUSTRYPORTAL_BASE_URL",
}

IMPORT_MODULES = ['ontoportal_client', 'ontoportal_client.api', 'ontoportal_client.constants', 'ontoportal_client.version']
IMPORT_CHECK = r"(?<![\w.])(?:ontoportal_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ONTOPORTAL_CLIENT_HELP = [
    "# ontoportal_client - مكتبة ontoportal_client للغة APL",
]

_ONTOPORTAL_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ontoportal_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ONTOPORTAL_CLIENT_CONSTS:
        return ONTOPORTAL_CLIENT_CONSTS[word]
    if word in ONTOPORTAL_CLIENT_FUNCS:
        return ONTOPORTAL_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ONTOPORTAL_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ONTOPORTAL_CLIENT_TOKEN.sub(_ontoportal_client_replace, text)
