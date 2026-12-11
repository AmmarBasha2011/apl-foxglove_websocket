"""مولّد تلقائياً — مكتبة foxglove_websocket لـ APL.

مكتبة foxglove_websocket للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية foxglove_websocket، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FOXGLOVE_WEBSOCKET_FUNCS = {
    "فوكسجلوف_ويبسوكيت_أنواع_احذف_ستاتوس_ميساجيس": "foxglove_websocket.types.RemoveStatusMessages",
    "فوكسجلوف_ويبسوكيت_أنواع_ادفيرتيس": "foxglove_websocket.types.Advertise",
    "فوكسجلوف_ويبسوكيت_أنواع_ادفيرتيس_سيرفيسيس": "foxglove_websocket.types.AdvertiseServices",
    "فوكسجلوف_ويبسوكيت_أنواع_باراميتير": "foxglove_websocket.types.Parameter",
    "فوكسجلوف_ويبسوكيت_أنواع_باراميتير_قيم": "foxglove_websocket.types.ParameterValues",
    "فوكسجلوف_ويبسوكيت_أنواع_بيناري_وبكود": "foxglove_websocket.types.BinaryOpcode",
    "فوكسجلوف_ويبسوكيت_أنواع_تشانيل": "foxglove_websocket.types.Channel",
    "فوكسجلوف_ويبسوكيت_أنواع_تشانيل_ويثاوت_يد": "foxglove_websocket.types.ChannelWithoutId",
    "فوكسجلوف_ويبسوكيت_أنواع_جلب_باراميتيرس": "foxglove_websocket.types.GetParameters",
    "فوكسجلوف_ويبسوكيت_أنواع_ستاتوس_ليفيل": "foxglove_websocket.types.StatusLevel",
    "فوكسجلوف_ويبسوكيت_أنواع_ستاتوس_ميساج": "foxglove_websocket.types.StatusMessage",
    "فوكسجلوف_ويبسوكيت_أنواع_سوبسكريب": "foxglove_websocket.types.Subscribe",
    "فوكسجلوف_ويبسوكيت_أنواع_سوبسكريب_باراميتير_وبداتيس": "foxglove_websocket.types.SubscribeParameterUpdates",
    "فوكسجلوف_ويبسوكيت_أنواع_سوبسكريبتيون": "foxglove_websocket.types.Subscription",
    "فوكسجلوف_ويبسوكيت_أنواع_سيرفير_معلومات": "foxglove_websocket.types.ServerInfo",
    "فوكسجلوف_ويبسوكيت_أنواع_سيرفيك": "foxglove_websocket.types.Service",
    "فوكسجلوف_ويبسوكيت_أنواع_سيرفيك_ريسبونس_ديفينيتيون": "foxglove_websocket.types.ServiceResponseDefinition",
    "فوكسجلوف_ويبسوكيت_أنواع_سيرفيك_ريكويست_ديفينيتيون": "foxglove_websocket.types.ServiceRequestDefinition",
    "فوكسجلوف_ويبسوكيت_أنواع_سيرفيك_ويثاوت_يد": "foxglove_websocket.types.ServiceWithoutId",
    "فوكسجلوف_ويبسوكيت_أنواع_ضبط_باراميتيرس": "foxglove_websocket.types.SetParameters",
    "فوكسجلوف_ويبسوكيت_أنواع_كلينت_ادفيرتيس": "foxglove_websocket.types.ClientAdvertise",
    "فوكسجلوف_ويبسوكيت_أنواع_كلينت_بيناري_وبكود": "foxglove_websocket.types.ClientBinaryOpcode",
    "فوكسجلوف_ويبسوكيت_أنواع_كلينت_تشانيل": "foxglove_websocket.types.ClientChannel",
    "فوكسجلوف_ويبسوكيت_أنواع_كلينت_ونادفيرتيس": "foxglove_websocket.types.ClientUnadvertise",
    "فوكسجلوف_ويبسوكيت_أنواع_ونادفيرتيس": "foxglove_websocket.types.Unadvertise",
    "فوكسجلوف_ويبسوكيت_أنواع_ونادفيرتيس_سيرفيسيس": "foxglove_websocket.types.UnadvertiseServices",
    "فوكسجلوف_ويبسوكيت_أنواع_ونسوبسكريب": "foxglove_websocket.types.Unsubscribe",
    "فوكسجلوف_ويبسوكيت_أنواع_ونسوبسكريب_باراميتير_وبداتيس": "foxglove_websocket.types.UnsubscribeParameterUpdates",
    "فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير": "foxglove_websocket.server.FoxgloveServer",
    "فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_أضف_تشانيل": "foxglove_websocket.server.FoxgloveServer.add_channel",
    "فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_أضف_سيرفيك": "foxglove_websocket.server.FoxgloveServer.add_service",
    "فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_أغلق": "foxglove_websocket.server.FoxgloveServer.close",
    "فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_احذف_تشانيل": "foxglove_websocket.server.FoxgloveServer.remove_channel",
    "فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_احذف_ستاتوس": "foxglove_websocket.server.FoxgloveServer.remove_status",
    "فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_احذف_سيرفيك": "foxglove_websocket.server.FoxgloveServer.remove_service",
    "فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_انتظار_كلوسيد": "foxglove_websocket.server.FoxgloveServer.wait_closed",
    "فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_انتظار_وبينيد": "foxglove_websocket.server.FoxgloveServer.wait_opened",
    "فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_بدء": "foxglove_websocket.server.FoxgloveServer.start",
    "فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_برودكاست_وقت": "foxglove_websocket.server.FoxgloveServer.broadcast_time",
    "فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_حدّث_باراميتيرس": "foxglove_websocket.server.FoxgloveServer.update_parameters",
    "فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_ريسيت_سيسيون_يد": "foxglove_websocket.server.FoxgloveServer.reset_session_id",
    "فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_سيند_ستاتوس": "foxglove_websocket.server.FoxgloveServer.send_status",
    "فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_سيند_ميساج": "foxglove_websocket.server.FoxgloveServer.send_message",
    "فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_ضبط_ليستينير": "foxglove_websocket.server.FoxgloveServer.set_listener",
    "فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_ليستينير": "foxglove_websocket.server.FoxgloveServerListener",
    "فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_ليستينير_عند_باراميتيرس_سوبسكريب": "foxglove_websocket.server.FoxgloveServerListener.on_parameters_subscribe",
    "فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_ليستينير_عند_جلب_باراميتيرس": "foxglove_websocket.server.FoxgloveServerListener.on_get_parameters",
    "فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_ليستينير_عند_سوبسكريب": "foxglove_websocket.server.FoxgloveServerListener.on_subscribe",
    "فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_ليستينير_عند_سيرفيك_ريكويست": "foxglove_websocket.server.FoxgloveServerListener.on_service_request",
    "فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_ليستينير_عند_ضبط_باراميتيرس": "foxglove_websocket.server.FoxgloveServerListener.on_set_parameters",
    "فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_ليستينير_عند_كلينت_ادفيرتيس": "foxglove_websocket.server.FoxgloveServerListener.on_client_advertise",
    "فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_ليستينير_عند_كلينت_ميساج": "foxglove_websocket.server.FoxgloveServerListener.on_client_message",
    "فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_ليستينير_عند_كلينت_ونادفيرتيس": "foxglove_websocket.server.FoxgloveServerListener.on_client_unadvertise",
    "فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_ليستينير_عند_ونسوبسكريب": "foxglove_websocket.server.FoxgloveServerListener.on_unsubscribe",
    "فوكسجلوف_ويبسوكيت_سيرفير_كلينت_حالة_كلينت_حالة": "foxglove_websocket.server.client_state.ClientState",
    "فوكسجلوف_ويبسوكيت_سيرفير_كلينت_حالة_كلينت_حالة_أضف_سوبسكريبتيون": "foxglove_websocket.server.client_state.ClientState.add_subscription",
    "فوكسجلوف_ويبسوكيت_سيرفير_كلينت_حالة_كلينت_حالة_أضف_كلينت_تشانيل": "foxglove_websocket.server.client_state.ClientState.add_client_channel",
    "فوكسجلوف_ويبسوكيت_سيرفير_كلينت_حالة_كلينت_حالة_احذف_تشانيل": "foxglove_websocket.server.client_state.ClientState.remove_channel",
    "فوكسجلوف_ويبسوكيت_سيرفير_كلينت_حالة_كلينت_حالة_احذف_سوبسكريبتيون": "foxglove_websocket.server.client_state.ClientState.remove_subscription",
    "فوكسجلوف_ويبسوكيت_سيرفير_كلينت_حالة_كلينت_حالة_احذف_كلينت_تشانيل": "foxglove_websocket.server.client_state.ClientState.remove_client_channel",
    "فوكسجلوف_ويبسوكيت_شغّل_كانسيلابل": "foxglove_websocket.run_cancellable",
    "فوكسجلوف_ويبسوكيت_يكسامبليس_بارام_سيرفير_مين": "foxglove_websocket.examples.param_server.main",
    "فوكسجلوف_ويبسوكيت_يكسامبليس_جسون_سيرفير_مين": "foxglove_websocket.examples.json_server.main",
}

FOXGLOVE_WEBSOCKET_CONSTS = {
    "فوكسجلوف_ويبسوكيت_أنواع_بيناري_وبكود_TIME": "foxglove_websocket.types.BinaryOpcode.TIME",
    "فوكسجلوف_ويبسوكيت_أنواع_بيناري_وبكود_سيرفيك_CALL_ريسبونس": "foxglove_websocket.types.BinaryOpcode.SERVICE_CALL_RESPONSE",
    "فوكسجلوف_ويبسوكيت_أنواع_بيناري_وبكود_ميساج_DATA": "foxglove_websocket.types.BinaryOpcode.MESSAGE_DATA",
    "فوكسجلوف_ويبسوكيت_أنواع_ستاتوس_ليفيل_ERROR": "foxglove_websocket.types.StatusLevel.ERROR",
    "فوكسجلوف_ويبسوكيت_أنواع_ستاتوس_ليفيل_INFO": "foxglove_websocket.types.StatusLevel.INFO",
    "فوكسجلوف_ويبسوكيت_أنواع_ستاتوس_ليفيل_وارنينج": "foxglove_websocket.types.StatusLevel.WARNING",
    "فوكسجلوف_ويبسوكيت_أنواع_كلينت_بيناري_وبكود_سيرفيك_CALL_ريكويست": "foxglove_websocket.types.ClientBinaryOpcode.SERVICE_CALL_REQUEST",
    "فوكسجلوف_ويبسوكيت_أنواع_كلينت_بيناري_وبكود_ميساج_DATA": "foxglove_websocket.types.ClientBinaryOpcode.MESSAGE_DATA",
}

IMPORT_MODULES = ['foxglove_websocket', 'foxglove_websocket.examples.json_server', 'foxglove_websocket.examples.param_server', 'foxglove_websocket.server', 'foxglove_websocket.server.client_state', 'foxglove_websocket.types']
IMPORT_CHECK = r"(?<![\w.])(?:foxglove_websocket)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FOXGLOVE_WEBSOCKET_HELP = [
    "# foxglove_websocket - مكتبة foxglove_websocket للغة APL",
]

_FOXGLOVE_WEBSOCKET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _foxglove_websocket_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FOXGLOVE_WEBSOCKET_CONSTS:
        return FOXGLOVE_WEBSOCKET_CONSTS[word]
    if word in FOXGLOVE_WEBSOCKET_FUNCS:
        return FOXGLOVE_WEBSOCKET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FOXGLOVE_WEBSOCKET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FOXGLOVE_WEBSOCKET_TOKEN.sub(_foxglove_websocket_replace, text)
