# مكتبة labmcp_ni_daqmx للغة APL

مكتبة labmcp_ni_daqmx للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `labmcp_ni_daqmx`.

## التثبيت

```
عمار مكتبة تحميل labmcp_ni_daqmx
```

أو من داخل مشروعك:

```apl
استورد labmcp_ni_daqmx
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `labmcp_ni_daqmx`، فلازم تكون متسطبة:

```
pip install labmcp-ni-daqmx
```

## الكلمات اللي بتضيفها

**83 عنصراً عربياً** (الدوال: 48، الثوابت: 35).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_دريفير_NIDAQ` | `labmcp_ni_daqmx.driver.NIDAQ` | دالة |
| `مكتبة_دريفير_NIDAQ_أغلق` | `labmcp_ni_daqmx.driver.NIDAQ.close` | دالة |
| `مكتبة_دريفير_NIDAQ_اقرأ_أسطر` | `labmcp_ni_daqmx.driver.NIDAQ.read_lines` | دالة |
| `مكتبة_دريفير_NIDAQ_اقرأ_ثيرموكاوبل` | `labmcp_ni_daqmx.driver.NIDAQ.read_thermocouple` | دالة |
| `مكتبة_دريفير_NIDAQ_اقرأ_فولتاج` | `labmcp_ni_daqmx.driver.NIDAQ.read_voltage` | دالة |
| `مكتبة_دريفير_NIDAQ_اكتب_أسطر` | `labmcp_ni_daqmx.driver.NIDAQ.write_lines` | دالة |
| `مكتبة_دريفير_NIDAQ_اكتب_فولتاج` | `labmcp_ni_daqmx.driver.NIDAQ.write_voltage` | دالة |
| `مكتبة_دريفير_NIDAQ_دريفير_فيرسيون` | `labmcp_ni_daqmx.driver.NIDAQ.driver_version` | دالة |
| `مكتبة_دريفير_NIDAQ_ديسكريب` | `labmcp_ni_daqmx.driver.NIDAQ.describe` | دالة |
| `مكتبة_دريفير_NIDAQ_ديفيك_ناميس` | `labmcp_ni_daqmx.driver.NIDAQ.device_names` | دالة |
| `مكتبة_دريفير_NIDAQ_ساف_حالة` | `labmcp_ni_daqmx.driver.NIDAQ.safe_state` | دالة |
| `مكتبة_دريفير_NIDAQ_قائمة_ديفيسيس` | `labmcp_ni_daqmx.driver.NIDAQ.list_devices` | دالة |
| `مكتبة_دريفير_NIDAQ_يدينتيفي` | `labmcp_ni_daqmx.driver.NIDAQ.identify` | دالة |
| `مكتبة_دريفير_اكويسيتيون` | `labmcp_ni_daqmx.driver.Acquisition` | دالة |
| `مكتبة_دريفير_حمّل_نيداقمكس` | `labmcp_ni_daqmx.driver.load_nidaqmx` | دالة |
| `مكتبة_دريفير_يكسباند_تشانيلس` | `labmcp_ni_daqmx.driver.expand_channels` | دالة |
| `مكتبة_سيرفير_اقرأ_انالوج` | `labmcp_ni_daqmx.server.read_analog` | دالة |
| `مكتبة_سيرفير_اقرأ_ثيرموكاوبل` | `labmcp_ni_daqmx.server.read_thermocouple` | دالة |
| `مكتبة_سيرفير_اقرأ_ديجيتال_أسطر` | `labmcp_ni_daqmx.server.read_digital_lines` | دالة |
| `مكتبة_سيرفير_اكتب_انالوج` | `labmcp_ni_daqmx.server.write_analog` | دالة |
| `مكتبة_سيرفير_اكتب_ديجيتال_أسطر` | `labmcp_ni_daqmx.server.write_digital_lines` | دالة |
| `مكتبة_سيرفير_اكويريد` | `labmcp_ni_daqmx.server.Acquired` | دالة |
| `مكتبة_سيرفير_انالوج_اوتبوت` | `labmcp_ni_daqmx.server.AnalogOutput` | دالة |
| `مكتبة_سيرفير_تشانيل_سوماري` | `labmcp_ni_daqmx.server.ChannelSummary` | دالة |
| `مكتبة_سيرفير_جلب_ديفيك_معلومات` | `labmcp_ni_daqmx.server.get_device_info` | دالة |
| `مكتبة_سيرفير_ديجيتال_أسطر` | `labmcp_ni_daqmx.server.DigitalLines` | دالة |
| `مكتبة_سيرفير_ديجيتال_اوتبوت` | `labmcp_ni_daqmx.server.DigitalOutput` | دالة |
| `مكتبة_سيرفير_ديفيك_سوماري` | `labmcp_ni_daqmx.server.DeviceSummary` | دالة |
| `مكتبة_سيرفير_ديفيك_قائمة` | `labmcp_ni_daqmx.server.DeviceList` | دالة |
| `مكتبة_سيرفير_ديفيك_معلومات` | `labmcp_ni_daqmx.server.DeviceInfo` | دالة |
| `مكتبة_سيرفير_ساف_حالة_ريبورت` | `labmcp_ni_daqmx.server.SafeStateReport` | دالة |
| `مكتبة_سيرفير_سطر_حالة` | `labmcp_ni_daqmx.server.LineState` | دالة |
| `مكتبة_سيرفير_ضبط_اوتبوتس_ساف` | `labmcp_ni_daqmx.server.set_outputs_safe` | دالة |
| `مكتبة_سيرفير_قائمة_ديفيسيس` | `labmcp_ni_daqmx.server.list_devices` | دالة |
| `مكتبة_سيرفير_كونيكت` | `labmcp_ni_daqmx.server.connect` | دالة |
| `مكتبة_سيرفير_مين` | `labmcp_ni_daqmx.server.main` | دالة |
| `مكتبة_سيمولاتور_CJC_ساورك` | `labmcp_ni_daqmx.simulator.CJCSource` | دالة |
| `مكتبة_سيمولاتور_اكويسيتيون_نوع` | `labmcp_ni_daqmx.simulator.AcquisitionType` | دالة |
| `مكتبة_سيمولاتور_تيرمينال_كونفيجوراتيون` | `labmcp_ni_daqmx.simulator.TerminalConfiguration` | دالة |
| `مكتبة_سيمولاتور_تيمبيراتور_ونيتس` | `labmcp_ni_daqmx.simulator.TemperatureUnits` | دالة |
| `مكتبة_سيمولاتور_ثيرموكاوبل_نوع` | `labmcp_ni_daqmx.simulator.ThermocoupleType` | دالة |
| `مكتبة_سيمولاتور_سطر_جراوبينج` | `labmcp_ni_daqmx.simulator.LineGrouping` | دالة |
| `مكتبة_سيمولاتور_سيم_داق_خطأ` | `labmcp_ni_daqmx.simulator.SimDaqError` | دالة |
| `مكتبة_سيمولاتور_سيم_داق_نوت_سوبورتيد_خطأ` | `labmcp_ni_daqmx.simulator.SimDaqNotSupportedError` | دالة |
| `مكتبة_سيمولاتور_سيم_داق_نوت_فاوند_خطأ` | `labmcp_ni_daqmx.simulator.SimDaqNotFoundError` | دالة |
| `مكتبة_سيمولاتور_سيمولاتيد_NIDA_قمكس` | `labmcp_ni_daqmx.simulator.SimulatedNIDAQmx` | دالة |
| `مكتبة_سيمولاتور_سيمولاتيد_NIDA_قمكس_تاسك` | `labmcp_ni_daqmx.simulator.SimulatedNIDAQmx.Task` | دالة |
| `مكتبة_سيمولاتور_ضرب_كاتيجوري` | `labmcp_ni_daqmx.simulator.ProductCategory` | دالة |
| `مكتبة_دريفير_HINTS` | `labmcp_ni_daqmx.driver._HINTS` | ثابت |
| `مكتبة_دريفير_LOCAL_بريفيكسيس` | `labmcp_ni_daqmx.driver._LOCAL_PREFIXES` | ثابت |
| `مكتبة_دريفير_MAX_RANGE_تشانيلس` | `labmcp_ni_daqmx.driver.MAX_RANGE_CHANNELS` | ثابت |
| `مكتبة_دريفير_ثيرموكاوبل_TYPES` | `labmcp_ni_daqmx.driver.THERMOCOUPLE_TYPES` | ثابت |
| `مكتبة_سيرفير_HARD_MAX_اكويسيتيون_S` | `labmcp_ni_daqmx.server.HARD_MAX_ACQUISITION_S` | ثابت |
| `مكتبة_سيرفير_اكويسيتيون_TOOL_مهلة_S` | `labmcp_ni_daqmx.server.ACQUISITION_TOOL_TIMEOUT_S` | ثابت |
| `مكتبة_سيمولاتور_CJC_ساورك_BUILT_IN` | `labmcp_ni_daqmx.simulator.CJCSource.BUILT_IN` | ثابت |
| `مكتبة_سيمولاتور_CJC_ساورك_سكانابل_تشانيل` | `labmcp_ni_daqmx.simulator.CJCSource.SCANNABLE_CHANNEL` | ثابت |
| `مكتبة_سيمولاتور_CJC_ساورك_كونستانت_USER_VALUE` | `labmcp_ni_daqmx.simulator.CJCSource.CONSTANT_USER_VALUE` | ثابت |
| `مكتبة_سيمولاتور_اكويسيتيون_نوع_HW_TIMED_سينجل_POINT` | `labmcp_ni_daqmx.simulator.AcquisitionType.HW_TIMED_SINGLE_POINT` | ثابت |
| `مكتبة_سيمولاتور_اكويسيتيون_نوع_فينيت` | `labmcp_ni_daqmx.simulator.AcquisitionType.FINITE` | ثابت |
| `مكتبة_سيمولاتور_اكويسيتيون_نوع_كونتينواوس` | `labmcp_ni_daqmx.simulator.AcquisitionType.CONTINUOUS` | ثابت |
| `مكتبة_سيمولاتور_تيرمينال_كونفيجوراتيون_DIFF` | `labmcp_ni_daqmx.simulator.TerminalConfiguration.DIFF` | ثابت |
| `مكتبة_سيمولاتور_تيرمينال_كونفيجوراتيون_NRSE` | `labmcp_ni_daqmx.simulator.TerminalConfiguration.NRSE` | ثابت |
| `مكتبة_سيمولاتور_تيرمينال_كونفيجوراتيون_RSE` | `labmcp_ni_daqmx.simulator.TerminalConfiguration.RSE` | ثابت |
| `مكتبة_سيمولاتور_تيرمينال_كونفيجوراتيون_افتراضي` | `labmcp_ni_daqmx.simulator.TerminalConfiguration.DEFAULT` | ثابت |
| `مكتبة_سيمولاتور_تيرمينال_كونفيجوراتيون_بسيودو_DIFF` | `labmcp_ni_daqmx.simulator.TerminalConfiguration.PSEUDO_DIFF` | ثابت |
| `مكتبة_سيمولاتور_تيمبيراتور_ونيتس_DEG_C` | `labmcp_ni_daqmx.simulator.TemperatureUnits.DEG_C` | ثابت |
| `مكتبة_سيمولاتور_تيمبيراتور_ونيتس_DEG_F` | `labmcp_ni_daqmx.simulator.TemperatureUnits.DEG_F` | ثابت |
| `مكتبة_سيمولاتور_تيمبيراتور_ونيتس_DEG_R` | `labmcp_ni_daqmx.simulator.TemperatureUnits.DEG_R` | ثابت |
| `مكتبة_سيمولاتور_تيمبيراتور_ونيتس_K` | `labmcp_ni_daqmx.simulator.TemperatureUnits.K` | ثابت |
| `مكتبة_سيمولاتور_ثيرموكاوبل_نوع_B` | `labmcp_ni_daqmx.simulator.ThermocoupleType.B` | ثابت |
| `مكتبة_سيمولاتور_ثيرموكاوبل_نوع_E` | `labmcp_ni_daqmx.simulator.ThermocoupleType.E` | ثابت |
| `مكتبة_سيمولاتور_ثيرموكاوبل_نوع_J` | `labmcp_ni_daqmx.simulator.ThermocoupleType.J` | ثابت |
| `مكتبة_سيمولاتور_ثيرموكاوبل_نوع_K` | `labmcp_ni_daqmx.simulator.ThermocoupleType.K` | ثابت |
| `مكتبة_سيمولاتور_ثيرموكاوبل_نوع_N` | `labmcp_ni_daqmx.simulator.ThermocoupleType.N` | ثابت |
| `مكتبة_سيمولاتور_ثيرموكاوبل_نوع_R` | `labmcp_ni_daqmx.simulator.ThermocoupleType.R` | ثابت |
| `مكتبة_سيمولاتور_ثيرموكاوبل_نوع_S` | `labmcp_ni_daqmx.simulator.ThermocoupleType.S` | ثابت |
| `مكتبة_سيمولاتور_ثيرموكاوبل_نوع_T` | `labmcp_ni_daqmx.simulator.ThermocoupleType.T` | ثابت |
| `مكتبة_سيمولاتور_سطر_جراوبينج_CHAN_FOR_ALL_LINES` | `labmcp_ni_daqmx.simulator.LineGrouping.CHAN_FOR_ALL_LINES` | ثابت |
| `مكتبة_سيمولاتور_سطر_جراوبينج_CHAN_PER_LINE` | `labmcp_ni_daqmx.simulator.LineGrouping.CHAN_PER_LINE` | ثابت |
| `مكتبة_سيمولاتور_ضرب_كاتيجوري_C_سيريس_مودول` | `labmcp_ni_daqmx.simulator.ProductCategory.C_SERIES_MODULE` | ثابت |
| `مكتبة_سيمولاتور_ضرب_كاتيجوري_M_سيريس_DAQ` | `labmcp_ni_daqmx.simulator.ProductCategory.M_SERIES_DAQ` | ثابت |
| `مكتبة_سيمولاتور_ضرب_كاتيجوري_X_سيريس_DAQ` | `labmcp_ni_daqmx.simulator.ProductCategory.X_SERIES_DAQ` | ثابت |
| `مكتبة_سيمولاتور_ضرب_كاتيجوري_وسبداق` | `labmcp_ni_daqmx.simulator.ProductCategory.USBDAQ` | ثابت |
