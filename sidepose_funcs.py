"""مولّد تلقائياً — مكتبة sidepose لـ APL.

مكتبة sidepose للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sidepose، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SIDEPOSE_FUNCS = {
    "مكتبة_انتشور_أساس_بوس_انتشور_أساس": "sidepose.anchor_base.PoseAnchorBase",
    "مكتبة_انتشور_أساس_بوس_انتشور_أساس_عنصر_تشانج": "sidepose.anchor_base.PoseAnchorBase.itemChange",
    "مكتبة_انتشورس_بوس_بون_انتشور": "sidepose.anchors.PoseBoneAnchor",
    "مكتبة_انتشورس_بوس_جوينت_انتشور": "sidepose.anchors.PoseJointAnchor",
    "مكتبة_انتشورس_بوس_فاك_انتشور": "sidepose.anchors.PoseFaceAnchor",
    "مكتبة_انتشورس_بوس_كيبوينت_انتشور": "sidepose.anchors.PoseKeypointAnchor",
    "مكتبة_ريجيستير_قمل_أنواع": "sidepose.register_qml_types",
    "مكتبة_كونترولير_بوس_كونترولير": "sidepose.controller.PoseController",
    "مكتبة_كونترولير_بوس_كونترولير_أدنى_بوس_بريسينك_كونفيدينك_تشانجيد": "sidepose.controller.PoseController.minPosePresenceConfidenceChanged",
    "مكتبة_كونترولير_بوس_كونترولير_أدنى_بوس_ديتيكتيون_كونفيدينك_تشانجيد": "sidepose.controller.PoseController.minPoseDetectionConfidenceChanged",
    "مكتبة_كونترولير_بوس_كونترولير_أدنى_تراكينج_كونفيدينك_تشانجيد": "sidepose.controller.PoseController.minTrackingConfidenceChanged",
    "مكتبة_كونترولير_بوس_كونترولير_باكيند_نتيجة_ريدي": "sidepose.controller.PoseController.backendResultReady",
    "مكتبة_كونترولير_بوس_كونترولير_بريماري_بيرسون_تشانجيد": "sidepose.controller.PoseController.primaryPersonChanged",
    "مكتبة_كونترولير_بوس_كونترولير_تراكينج_ينابليد_تشانجيد": "sidepose.controller.PoseController.trackingEnabledChanged",
    "مكتبة_كونترولير_بوس_كونترولير_تيليميتري_وبداتيد": "sidepose.controller.PoseController.telemetryUpdated",
    "مكتبة_كونترولير_بوس_كونترولير_خطأ": "sidepose.controller.PoseController.error",
    "مكتبة_كونترولير_بوس_كونترولير_فرام_حجم_تشانجيد": "sidepose.controller.PoseController.frameSizeChanged",
    "مكتبة_كونترولير_بوس_كونترولير_نوم_بوسيس_تشانجيد": "sidepose.controller.PoseController.numPosesChanged",
    "مكتبة_كونستانتس_بوس_كونستانتس": "sidepose.constants.PoseConstants",
    "مكتبة_مابينج_كومبوت_سكال_وفسيت": "sidepose.mapping.compute_scale_offset",
    "مكتبة_موديل_B_بوكس_وبجيكت": "sidepose.model.BBoxObject",
    "مكتبة_موديل_بوس_فرام_وبجيكت": "sidepose.model.PoseFrameObject",
    "مكتبة_موديل_بيرسون_وبجيكت": "sidepose.model.PersonObject",
    "مكتبة_موديل_بيرسون_وبجيكت_تشانجيد": "sidepose.model.PersonObject.changed",
    "مكتبة_موديل_بيوبل_موديل": "sidepose.model.PeopleModel",
    "مكتبة_موديل_بيوبل_موديل_بيانات": "sidepose.model.PeopleModel.data",
    "مكتبة_موديل_بيوبل_موديل_بيرسون_عند": "sidepose.model.PeopleModel.personAt",
    "مكتبة_موديل_بيوبل_موديل_رو_عدد": "sidepose.model.PeopleModel.rowCount",
    "مكتبة_موديل_بيوبل_موديل_رول_ناميس": "sidepose.model.PeopleModel.roleNames",
    "مكتبة_موديل_بيوبل_موديل_ضبط_بيوبل": "sidepose.model.PeopleModel.setPeople",
    "مكتبة_موديل_بيوبل_موديل_عدد_تشانجيد": "sidepose.model.PeopleModel.countChanged",
    "مكتبة_موديل_تيليميتري_وبجيكت": "sidepose.model.TelemetryObject",
    "مكتبة_موديل_تيليميتري_وبجيكت_ضبط_فبس": "sidepose.model.TelemetryObject.setFps",
    "مكتبة_موديل_تيليميتري_وبجيكت_وبداتيد": "sidepose.model.TelemetryObject.updated",
    "مكتبة_موديل_كيبوينت_وبجيكت": "sidepose.model.KeypointObject",
    "مكتبة_موديل_هوب_ريسولف_موديل_اسيت": "sidepose.model_hub.resolve_model_asset",
    "مكتبة_وفيرلي_بوس_وفيرلي": "sidepose.overlay.PoseOverlay",
    "مكتبة_وفيرلي_بوس_وفيرلي_بينت": "sidepose.overlay.PoseOverlay.paint",
}

SIDEPOSE_CONSTS = {
}

IMPORT_MODULES = ['sidepose', 'sidepose.anchor_base', 'sidepose.anchors', 'sidepose.constants', 'sidepose.controller', 'sidepose.mapping', 'sidepose.model', 'sidepose.model_hub', 'sidepose.overlay']
IMPORT_CHECK = r"(?<![\w.])(?:sidepose)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SIDEPOSE_HELP = [
    "# sidepose - مكتبة sidepose للغة APL",
]

_SIDEPOSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sidepose_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SIDEPOSE_CONSTS:
        return SIDEPOSE_CONSTS[word]
    if word in SIDEPOSE_FUNCS:
        return SIDEPOSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SIDEPOSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SIDEPOSE_TOKEN.sub(_sidepose_replace, text)
