# مكتبة foxglove_websocket للغة APL

مكتبة foxglove_websocket للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `foxglove_websocket`.

## التثبيت

```
عمار مكتبة تحميل foxglove_websocket
```

أو من داخل مشروعك:

```apl
استورد foxglove_websocket
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `foxglove_websocket`، فلازم تكون متسطبة:

```
pip install foxglove-websocket
```

## الكلمات اللي بتضيفها

**71 عنصراً عربياً** (الدوال: 63، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فوكسجلوف_ويبسوكيت_أنواع_احذف_ستاتوس_ميساجيس` | `foxglove_websocket.types.RemoveStatusMessages` | دالة |
| `فوكسجلوف_ويبسوكيت_أنواع_ادفيرتيس` | `foxglove_websocket.types.Advertise` | دالة |
| `فوكسجلوف_ويبسوكيت_أنواع_ادفيرتيس_سيرفيسيس` | `foxglove_websocket.types.AdvertiseServices` | دالة |
| `فوكسجلوف_ويبسوكيت_أنواع_باراميتير` | `foxglove_websocket.types.Parameter` | دالة |
| `فوكسجلوف_ويبسوكيت_أنواع_باراميتير_قيم` | `foxglove_websocket.types.ParameterValues` | دالة |
| `فوكسجلوف_ويبسوكيت_أنواع_بيناري_وبكود` | `foxglove_websocket.types.BinaryOpcode` | دالة |
| `فوكسجلوف_ويبسوكيت_أنواع_تشانيل` | `foxglove_websocket.types.Channel` | دالة |
| `فوكسجلوف_ويبسوكيت_أنواع_تشانيل_ويثاوت_يد` | `foxglove_websocket.types.ChannelWithoutId` | دالة |
| `فوكسجلوف_ويبسوكيت_أنواع_جلب_باراميتيرس` | `foxglove_websocket.types.GetParameters` | دالة |
| `فوكسجلوف_ويبسوكيت_أنواع_ستاتوس_ليفيل` | `foxglove_websocket.types.StatusLevel` | دالة |
| `فوكسجلوف_ويبسوكيت_أنواع_ستاتوس_ميساج` | `foxglove_websocket.types.StatusMessage` | دالة |
| `فوكسجلوف_ويبسوكيت_أنواع_سوبسكريب` | `foxglove_websocket.types.Subscribe` | دالة |
| `فوكسجلوف_ويبسوكيت_أنواع_سوبسكريب_باراميتير_وبداتيس` | `foxglove_websocket.types.SubscribeParameterUpdates` | دالة |
| `فوكسجلوف_ويبسوكيت_أنواع_سوبسكريبتيون` | `foxglove_websocket.types.Subscription` | دالة |
| `فوكسجلوف_ويبسوكيت_أنواع_سيرفير_معلومات` | `foxglove_websocket.types.ServerInfo` | دالة |
| `فوكسجلوف_ويبسوكيت_أنواع_سيرفيك` | `foxglove_websocket.types.Service` | دالة |
| `فوكسجلوف_ويبسوكيت_أنواع_سيرفيك_ريسبونس_ديفينيتيون` | `foxglove_websocket.types.ServiceResponseDefinition` | دالة |
| `فوكسجلوف_ويبسوكيت_أنواع_سيرفيك_ريكويست_ديفينيتيون` | `foxglove_websocket.types.ServiceRequestDefinition` | دالة |
| `فوكسجلوف_ويبسوكيت_أنواع_سيرفيك_ويثاوت_يد` | `foxglove_websocket.types.ServiceWithoutId` | دالة |
| `فوكسجلوف_ويبسوكيت_أنواع_ضبط_باراميتيرس` | `foxglove_websocket.types.SetParameters` | دالة |
| `فوكسجلوف_ويبسوكيت_أنواع_كلينت_ادفيرتيس` | `foxglove_websocket.types.ClientAdvertise` | دالة |
| `فوكسجلوف_ويبسوكيت_أنواع_كلينت_بيناري_وبكود` | `foxglove_websocket.types.ClientBinaryOpcode` | دالة |
| `فوكسجلوف_ويبسوكيت_أنواع_كلينت_تشانيل` | `foxglove_websocket.types.ClientChannel` | دالة |
| `فوكسجلوف_ويبسوكيت_أنواع_كلينت_ونادفيرتيس` | `foxglove_websocket.types.ClientUnadvertise` | دالة |
| `فوكسجلوف_ويبسوكيت_أنواع_ونادفيرتيس` | `foxglove_websocket.types.Unadvertise` | دالة |
| `فوكسجلوف_ويبسوكيت_أنواع_ونادفيرتيس_سيرفيسيس` | `foxglove_websocket.types.UnadvertiseServices` | دالة |
| `فوكسجلوف_ويبسوكيت_أنواع_ونسوبسكريب` | `foxglove_websocket.types.Unsubscribe` | دالة |
| `فوكسجلوف_ويبسوكيت_أنواع_ونسوبسكريب_باراميتير_وبداتيس` | `foxglove_websocket.types.UnsubscribeParameterUpdates` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير` | `foxglove_websocket.server.FoxgloveServer` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_أضف_تشانيل` | `foxglove_websocket.server.FoxgloveServer.add_channel` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_أضف_سيرفيك` | `foxglove_websocket.server.FoxgloveServer.add_service` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_أغلق` | `foxglove_websocket.server.FoxgloveServer.close` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_احذف_تشانيل` | `foxglove_websocket.server.FoxgloveServer.remove_channel` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_احذف_ستاتوس` | `foxglove_websocket.server.FoxgloveServer.remove_status` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_احذف_سيرفيك` | `foxglove_websocket.server.FoxgloveServer.remove_service` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_انتظار_كلوسيد` | `foxglove_websocket.server.FoxgloveServer.wait_closed` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_انتظار_وبينيد` | `foxglove_websocket.server.FoxgloveServer.wait_opened` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_بدء` | `foxglove_websocket.server.FoxgloveServer.start` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_برودكاست_وقت` | `foxglove_websocket.server.FoxgloveServer.broadcast_time` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_حدّث_باراميتيرس` | `foxglove_websocket.server.FoxgloveServer.update_parameters` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_ريسيت_سيسيون_يد` | `foxglove_websocket.server.FoxgloveServer.reset_session_id` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_سيند_ستاتوس` | `foxglove_websocket.server.FoxgloveServer.send_status` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_سيند_ميساج` | `foxglove_websocket.server.FoxgloveServer.send_message` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_ضبط_ليستينير` | `foxglove_websocket.server.FoxgloveServer.set_listener` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_ليستينير` | `foxglove_websocket.server.FoxgloveServerListener` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_ليستينير_عند_باراميتيرس_سوبسكريب` | `foxglove_websocket.server.FoxgloveServerListener.on_parameters_subscribe` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_ليستينير_عند_جلب_باراميتيرس` | `foxglove_websocket.server.FoxgloveServerListener.on_get_parameters` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_ليستينير_عند_سوبسكريب` | `foxglove_websocket.server.FoxgloveServerListener.on_subscribe` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_ليستينير_عند_سيرفيك_ريكويست` | `foxglove_websocket.server.FoxgloveServerListener.on_service_request` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_ليستينير_عند_ضبط_باراميتيرس` | `foxglove_websocket.server.FoxgloveServerListener.on_set_parameters` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_ليستينير_عند_كلينت_ادفيرتيس` | `foxglove_websocket.server.FoxgloveServerListener.on_client_advertise` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_ليستينير_عند_كلينت_ميساج` | `foxglove_websocket.server.FoxgloveServerListener.on_client_message` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_ليستينير_عند_كلينت_ونادفيرتيس` | `foxglove_websocket.server.FoxgloveServerListener.on_client_unadvertise` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_فوكسجلوف_سيرفير_ليستينير_عند_ونسوبسكريب` | `foxglove_websocket.server.FoxgloveServerListener.on_unsubscribe` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_كلينت_حالة_كلينت_حالة` | `foxglove_websocket.server.client_state.ClientState` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_كلينت_حالة_كلينت_حالة_أضف_سوبسكريبتيون` | `foxglove_websocket.server.client_state.ClientState.add_subscription` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_كلينت_حالة_كلينت_حالة_أضف_كلينت_تشانيل` | `foxglove_websocket.server.client_state.ClientState.add_client_channel` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_كلينت_حالة_كلينت_حالة_احذف_تشانيل` | `foxglove_websocket.server.client_state.ClientState.remove_channel` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_كلينت_حالة_كلينت_حالة_احذف_سوبسكريبتيون` | `foxglove_websocket.server.client_state.ClientState.remove_subscription` | دالة |
| `فوكسجلوف_ويبسوكيت_سيرفير_كلينت_حالة_كلينت_حالة_احذف_كلينت_تشانيل` | `foxglove_websocket.server.client_state.ClientState.remove_client_channel` | دالة |
| `فوكسجلوف_ويبسوكيت_شغّل_كانسيلابل` | `foxglove_websocket.run_cancellable` | دالة |
| `فوكسجلوف_ويبسوكيت_يكسامبليس_بارام_سيرفير_مين` | `foxglove_websocket.examples.param_server.main` | دالة |
| `فوكسجلوف_ويبسوكيت_يكسامبليس_جسون_سيرفير_مين` | `foxglove_websocket.examples.json_server.main` | دالة |
| `فوكسجلوف_ويبسوكيت_أنواع_بيناري_وبكود_TIME` | `foxglove_websocket.types.BinaryOpcode.TIME` | ثابت |
| `فوكسجلوف_ويبسوكيت_أنواع_بيناري_وبكود_سيرفيك_CALL_ريسبونس` | `foxglove_websocket.types.BinaryOpcode.SERVICE_CALL_RESPONSE` | ثابت |
| `فوكسجلوف_ويبسوكيت_أنواع_بيناري_وبكود_ميساج_DATA` | `foxglove_websocket.types.BinaryOpcode.MESSAGE_DATA` | ثابت |
| `فوكسجلوف_ويبسوكيت_أنواع_ستاتوس_ليفيل_ERROR` | `foxglove_websocket.types.StatusLevel.ERROR` | ثابت |
| `فوكسجلوف_ويبسوكيت_أنواع_ستاتوس_ليفيل_INFO` | `foxglove_websocket.types.StatusLevel.INFO` | ثابت |
| `فوكسجلوف_ويبسوكيت_أنواع_ستاتوس_ليفيل_وارنينج` | `foxglove_websocket.types.StatusLevel.WARNING` | ثابت |
| `فوكسجلوف_ويبسوكيت_أنواع_كلينت_بيناري_وبكود_سيرفيك_CALL_ريكويست` | `foxglove_websocket.types.ClientBinaryOpcode.SERVICE_CALL_REQUEST` | ثابت |
| `فوكسجلوف_ويبسوكيت_أنواع_كلينت_بيناري_وبكود_ميساج_DATA` | `foxglove_websocket.types.ClientBinaryOpcode.MESSAGE_DATA` | ثابت |
