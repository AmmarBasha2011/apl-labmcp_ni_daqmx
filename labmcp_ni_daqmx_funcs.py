"""مولّد تلقائياً — مكتبة labmcp_ni_daqmx لـ APL.

مكتبة labmcp_ni_daqmx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية labmcp_ni_daqmx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LABMCP_NI_DAQMX_FUNCS = {
    "مكتبة_دريفير_NIDAQ": "labmcp_ni_daqmx.driver.NIDAQ",
    "مكتبة_دريفير_NIDAQ_أغلق": "labmcp_ni_daqmx.driver.NIDAQ.close",
    "مكتبة_دريفير_NIDAQ_اقرأ_أسطر": "labmcp_ni_daqmx.driver.NIDAQ.read_lines",
    "مكتبة_دريفير_NIDAQ_اقرأ_ثيرموكاوبل": "labmcp_ni_daqmx.driver.NIDAQ.read_thermocouple",
    "مكتبة_دريفير_NIDAQ_اقرأ_فولتاج": "labmcp_ni_daqmx.driver.NIDAQ.read_voltage",
    "مكتبة_دريفير_NIDAQ_اكتب_أسطر": "labmcp_ni_daqmx.driver.NIDAQ.write_lines",
    "مكتبة_دريفير_NIDAQ_اكتب_فولتاج": "labmcp_ni_daqmx.driver.NIDAQ.write_voltage",
    "مكتبة_دريفير_NIDAQ_دريفير_فيرسيون": "labmcp_ni_daqmx.driver.NIDAQ.driver_version",
    "مكتبة_دريفير_NIDAQ_ديسكريب": "labmcp_ni_daqmx.driver.NIDAQ.describe",
    "مكتبة_دريفير_NIDAQ_ديفيك_ناميس": "labmcp_ni_daqmx.driver.NIDAQ.device_names",
    "مكتبة_دريفير_NIDAQ_ساف_حالة": "labmcp_ni_daqmx.driver.NIDAQ.safe_state",
    "مكتبة_دريفير_NIDAQ_قائمة_ديفيسيس": "labmcp_ni_daqmx.driver.NIDAQ.list_devices",
    "مكتبة_دريفير_NIDAQ_يدينتيفي": "labmcp_ni_daqmx.driver.NIDAQ.identify",
    "مكتبة_دريفير_اكويسيتيون": "labmcp_ni_daqmx.driver.Acquisition",
    "مكتبة_دريفير_حمّل_نيداقمكس": "labmcp_ni_daqmx.driver.load_nidaqmx",
    "مكتبة_دريفير_يكسباند_تشانيلس": "labmcp_ni_daqmx.driver.expand_channels",
    "مكتبة_سيرفير_اقرأ_انالوج": "labmcp_ni_daqmx.server.read_analog",
    "مكتبة_سيرفير_اقرأ_ثيرموكاوبل": "labmcp_ni_daqmx.server.read_thermocouple",
    "مكتبة_سيرفير_اقرأ_ديجيتال_أسطر": "labmcp_ni_daqmx.server.read_digital_lines",
    "مكتبة_سيرفير_اكتب_انالوج": "labmcp_ni_daqmx.server.write_analog",
    "مكتبة_سيرفير_اكتب_ديجيتال_أسطر": "labmcp_ni_daqmx.server.write_digital_lines",
    "مكتبة_سيرفير_اكويريد": "labmcp_ni_daqmx.server.Acquired",
    "مكتبة_سيرفير_انالوج_اوتبوت": "labmcp_ni_daqmx.server.AnalogOutput",
    "مكتبة_سيرفير_تشانيل_سوماري": "labmcp_ni_daqmx.server.ChannelSummary",
    "مكتبة_سيرفير_جلب_ديفيك_معلومات": "labmcp_ni_daqmx.server.get_device_info",
    "مكتبة_سيرفير_ديجيتال_أسطر": "labmcp_ni_daqmx.server.DigitalLines",
    "مكتبة_سيرفير_ديجيتال_اوتبوت": "labmcp_ni_daqmx.server.DigitalOutput",
    "مكتبة_سيرفير_ديفيك_سوماري": "labmcp_ni_daqmx.server.DeviceSummary",
    "مكتبة_سيرفير_ديفيك_قائمة": "labmcp_ni_daqmx.server.DeviceList",
    "مكتبة_سيرفير_ديفيك_معلومات": "labmcp_ni_daqmx.server.DeviceInfo",
    "مكتبة_سيرفير_ساف_حالة_ريبورت": "labmcp_ni_daqmx.server.SafeStateReport",
    "مكتبة_سيرفير_سطر_حالة": "labmcp_ni_daqmx.server.LineState",
    "مكتبة_سيرفير_ضبط_اوتبوتس_ساف": "labmcp_ni_daqmx.server.set_outputs_safe",
    "مكتبة_سيرفير_قائمة_ديفيسيس": "labmcp_ni_daqmx.server.list_devices",
    "مكتبة_سيرفير_كونيكت": "labmcp_ni_daqmx.server.connect",
    "مكتبة_سيرفير_مين": "labmcp_ni_daqmx.server.main",
    "مكتبة_سيمولاتور_CJC_ساورك": "labmcp_ni_daqmx.simulator.CJCSource",
    "مكتبة_سيمولاتور_اكويسيتيون_نوع": "labmcp_ni_daqmx.simulator.AcquisitionType",
    "مكتبة_سيمولاتور_تيرمينال_كونفيجوراتيون": "labmcp_ni_daqmx.simulator.TerminalConfiguration",
    "مكتبة_سيمولاتور_تيمبيراتور_ونيتس": "labmcp_ni_daqmx.simulator.TemperatureUnits",
    "مكتبة_سيمولاتور_ثيرموكاوبل_نوع": "labmcp_ni_daqmx.simulator.ThermocoupleType",
    "مكتبة_سيمولاتور_سطر_جراوبينج": "labmcp_ni_daqmx.simulator.LineGrouping",
    "مكتبة_سيمولاتور_سيم_داق_خطأ": "labmcp_ni_daqmx.simulator.SimDaqError",
    "مكتبة_سيمولاتور_سيم_داق_نوت_سوبورتيد_خطأ": "labmcp_ni_daqmx.simulator.SimDaqNotSupportedError",
    "مكتبة_سيمولاتور_سيم_داق_نوت_فاوند_خطأ": "labmcp_ni_daqmx.simulator.SimDaqNotFoundError",
    "مكتبة_سيمولاتور_سيمولاتيد_NIDA_قمكس": "labmcp_ni_daqmx.simulator.SimulatedNIDAQmx",
    "مكتبة_سيمولاتور_سيمولاتيد_NIDA_قمكس_تاسك": "labmcp_ni_daqmx.simulator.SimulatedNIDAQmx.Task",
    "مكتبة_سيمولاتور_ضرب_كاتيجوري": "labmcp_ni_daqmx.simulator.ProductCategory",
}

LABMCP_NI_DAQMX_CONSTS = {
    "مكتبة_دريفير_HINTS": "labmcp_ni_daqmx.driver._HINTS",
    "مكتبة_دريفير_LOCAL_بريفيكسيس": "labmcp_ni_daqmx.driver._LOCAL_PREFIXES",
    "مكتبة_دريفير_MAX_RANGE_تشانيلس": "labmcp_ni_daqmx.driver.MAX_RANGE_CHANNELS",
    "مكتبة_دريفير_ثيرموكاوبل_TYPES": "labmcp_ni_daqmx.driver.THERMOCOUPLE_TYPES",
    "مكتبة_سيرفير_HARD_MAX_اكويسيتيون_S": "labmcp_ni_daqmx.server.HARD_MAX_ACQUISITION_S",
    "مكتبة_سيرفير_اكويسيتيون_TOOL_مهلة_S": "labmcp_ni_daqmx.server.ACQUISITION_TOOL_TIMEOUT_S",
    "مكتبة_سيمولاتور_CJC_ساورك_BUILT_IN": "labmcp_ni_daqmx.simulator.CJCSource.BUILT_IN",
    "مكتبة_سيمولاتور_CJC_ساورك_سكانابل_تشانيل": "labmcp_ni_daqmx.simulator.CJCSource.SCANNABLE_CHANNEL",
    "مكتبة_سيمولاتور_CJC_ساورك_كونستانت_USER_VALUE": "labmcp_ni_daqmx.simulator.CJCSource.CONSTANT_USER_VALUE",
    "مكتبة_سيمولاتور_اكويسيتيون_نوع_HW_TIMED_سينجل_POINT": "labmcp_ni_daqmx.simulator.AcquisitionType.HW_TIMED_SINGLE_POINT",
    "مكتبة_سيمولاتور_اكويسيتيون_نوع_فينيت": "labmcp_ni_daqmx.simulator.AcquisitionType.FINITE",
    "مكتبة_سيمولاتور_اكويسيتيون_نوع_كونتينواوس": "labmcp_ni_daqmx.simulator.AcquisitionType.CONTINUOUS",
    "مكتبة_سيمولاتور_تيرمينال_كونفيجوراتيون_DIFF": "labmcp_ni_daqmx.simulator.TerminalConfiguration.DIFF",
    "مكتبة_سيمولاتور_تيرمينال_كونفيجوراتيون_NRSE": "labmcp_ni_daqmx.simulator.TerminalConfiguration.NRSE",
    "مكتبة_سيمولاتور_تيرمينال_كونفيجوراتيون_RSE": "labmcp_ni_daqmx.simulator.TerminalConfiguration.RSE",
    "مكتبة_سيمولاتور_تيرمينال_كونفيجوراتيون_افتراضي": "labmcp_ni_daqmx.simulator.TerminalConfiguration.DEFAULT",
    "مكتبة_سيمولاتور_تيرمينال_كونفيجوراتيون_بسيودو_DIFF": "labmcp_ni_daqmx.simulator.TerminalConfiguration.PSEUDO_DIFF",
    "مكتبة_سيمولاتور_تيمبيراتور_ونيتس_DEG_C": "labmcp_ni_daqmx.simulator.TemperatureUnits.DEG_C",
    "مكتبة_سيمولاتور_تيمبيراتور_ونيتس_DEG_F": "labmcp_ni_daqmx.simulator.TemperatureUnits.DEG_F",
    "مكتبة_سيمولاتور_تيمبيراتور_ونيتس_DEG_R": "labmcp_ni_daqmx.simulator.TemperatureUnits.DEG_R",
    "مكتبة_سيمولاتور_تيمبيراتور_ونيتس_K": "labmcp_ni_daqmx.simulator.TemperatureUnits.K",
    "مكتبة_سيمولاتور_ثيرموكاوبل_نوع_B": "labmcp_ni_daqmx.simulator.ThermocoupleType.B",
    "مكتبة_سيمولاتور_ثيرموكاوبل_نوع_E": "labmcp_ni_daqmx.simulator.ThermocoupleType.E",
    "مكتبة_سيمولاتور_ثيرموكاوبل_نوع_J": "labmcp_ni_daqmx.simulator.ThermocoupleType.J",
    "مكتبة_سيمولاتور_ثيرموكاوبل_نوع_K": "labmcp_ni_daqmx.simulator.ThermocoupleType.K",
    "مكتبة_سيمولاتور_ثيرموكاوبل_نوع_N": "labmcp_ni_daqmx.simulator.ThermocoupleType.N",
    "مكتبة_سيمولاتور_ثيرموكاوبل_نوع_R": "labmcp_ni_daqmx.simulator.ThermocoupleType.R",
    "مكتبة_سيمولاتور_ثيرموكاوبل_نوع_S": "labmcp_ni_daqmx.simulator.ThermocoupleType.S",
    "مكتبة_سيمولاتور_ثيرموكاوبل_نوع_T": "labmcp_ni_daqmx.simulator.ThermocoupleType.T",
    "مكتبة_سيمولاتور_سطر_جراوبينج_CHAN_FOR_ALL_LINES": "labmcp_ni_daqmx.simulator.LineGrouping.CHAN_FOR_ALL_LINES",
    "مكتبة_سيمولاتور_سطر_جراوبينج_CHAN_PER_LINE": "labmcp_ni_daqmx.simulator.LineGrouping.CHAN_PER_LINE",
    "مكتبة_سيمولاتور_ضرب_كاتيجوري_C_سيريس_مودول": "labmcp_ni_daqmx.simulator.ProductCategory.C_SERIES_MODULE",
    "مكتبة_سيمولاتور_ضرب_كاتيجوري_M_سيريس_DAQ": "labmcp_ni_daqmx.simulator.ProductCategory.M_SERIES_DAQ",
    "مكتبة_سيمولاتور_ضرب_كاتيجوري_X_سيريس_DAQ": "labmcp_ni_daqmx.simulator.ProductCategory.X_SERIES_DAQ",
    "مكتبة_سيمولاتور_ضرب_كاتيجوري_وسبداق": "labmcp_ni_daqmx.simulator.ProductCategory.USBDAQ",
}

IMPORT_MODULES = ['labmcp_ni_daqmx', 'labmcp_ni_daqmx.driver', 'labmcp_ni_daqmx.server', 'labmcp_ni_daqmx.simulator']
IMPORT_CHECK = r"(?<![\w.])(?:labmcp_ni_daqmx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LABMCP_NI_DAQMX_HELP = [
    "# labmcp_ni_daqmx - مكتبة labmcp_ni_daqmx للغة APL",
]

_LABMCP_NI_DAQMX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _labmcp_ni_daqmx_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LABMCP_NI_DAQMX_CONSTS:
        return LABMCP_NI_DAQMX_CONSTS[word]
    if word in LABMCP_NI_DAQMX_FUNCS:
        return LABMCP_NI_DAQMX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LABMCP_NI_DAQMX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LABMCP_NI_DAQMX_TOKEN.sub(_labmcp_ni_daqmx_replace, text)
