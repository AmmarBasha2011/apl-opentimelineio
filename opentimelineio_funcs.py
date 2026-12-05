"""مولّد تلقائياً — مكتبة opentimelineio لـ APL.

مكتبة opentimelineio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية opentimelineio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENTIMELINEIO_FUNCS = {
    "وبينتيميلينيو_ادابتيرس_ادابتير_ادابتير": "opentimelineio.adapters.adapter.Adapter",
    "وبينتيميلينيو_ادابتيرس_ادابتير_ادابتير_ادابتير_هوك_ناميس": "opentimelineio.adapters.adapter.Adapter.adapter_hook_names",
    "وبينتيميلينيو_ادابتيرس_ادابتير_ادابتير_اقرأ_فروم_ملف": "opentimelineio.adapters.adapter.Adapter.read_from_file",
    "وبينتيميلينيو_ادابتيرس_ادابتير_ادابتير_اقرأ_فروم_نص": "opentimelineio.adapters.adapter.Adapter.read_from_string",
    "وبينتيميلينيو_ادابتيرس_ادابتير_ادابتير_اكتب_إلى_ملف": "opentimelineio.adapters.adapter.Adapter.write_to_file",
    "وبينتيميلينيو_ادابتيرس_ادابتير_ادابتير_اكتب_إلى_نص": "opentimelineio.adapters.adapter.Adapter.write_to_string",
    "وبينتيميلينيو_ادابتيرس_ادابتير_ادابتير_بلوجين_معلومات_طبّق": "opentimelineio.adapters.adapter.Adapter.plugin_info_map",
    "وبينتيميلينيو_ادابتيرس_ادابتير_ادابتير_يملك_فيتور": "opentimelineio.adapters.adapter.Adapter.has_feature",
    "وبينتيميلينيو_ادابتيرس_افيلابل_ادابتير_ناميس": "opentimelineio.adapters.available_adapter_names",
    "وبينتيميلينيو_ادابتيرس_اقرأ_فروم_ملف": "opentimelineio.adapters.read_from_file",
    "وبينتيميلينيو_ادابتيرس_اقرأ_فروم_نص": "opentimelineio.adapters.read_from_string",
    "وبينتيميلينيو_ادابتيرس_اكتب_إلى_ملف": "opentimelineio.adapters.write_to_file",
    "وبينتيميلينيو_ادابتيرس_اكتب_إلى_نص": "opentimelineio.adapters.write_to_string",
    "وبينتيميلينيو_ادابتيرس_سوفيكسيس_ويث_ديفينيد_ادابتيرس": "opentimelineio.adapters.suffixes_with_defined_adapters",
    "وبينتيميلينيو_ادابتيرس_فروم_اسم": "opentimelineio.adapters.from_name",
    "وبينتيميلينيو_ادابتيرس_فروم_فيليباث": "opentimelineio.adapters.from_filepath",
    "وبينتيميلينيو_ادابتيرس_ملف_بوندل_وتيلس_ريفيرينك_كلونيد_اند_ميسينج": "opentimelineio.adapters.file_bundle_utils.reference_cloned_and_missing",
    "وبينتيميلينيو_ادابتيرس_ملف_بوندل_وتيلس_ميديا_ريفيرينك_بوليسي": "opentimelineio.adapters.file_bundle_utils.MediaReferencePolicy",
    "وبينتيميلينيو_ادابتيرس_ملف_بوندل_وتيلس_نوت_A_ملف_عند_ديسك": "opentimelineio.adapters.file_bundle_utils.NotAFileOnDisk",
    "وبينتيميلينيو_ادابتيرس_وتيو_جسون_اقرأ_فروم_ملف": "opentimelineio.adapters.otio_json.read_from_file",
    "وبينتيميلينيو_ادابتيرس_وتيو_جسون_اقرأ_فروم_نص": "opentimelineio.adapters.otio_json.read_from_string",
    "وبينتيميلينيو_ادابتيرس_وتيو_جسون_اكتب_إلى_ملف": "opentimelineio.adapters.otio_json.write_to_file",
    "وبينتيميلينيو_ادابتيرس_وتيو_جسون_اكتب_إلى_نص": "opentimelineio.adapters.otio_json.write_to_string",
    "وبينتيميلينيو_ادابتيرس_وتيود_اقرأ_فروم_ملف": "opentimelineio.adapters.otiod.read_from_file",
    "وبينتيميلينيو_ادابتيرس_وتيود_اكتب_إلى_ملف": "opentimelineio.adapters.otiod.write_to_file",
    "وبينتيميلينيو_ادابتيرس_وتيوز_اقرأ_فروم_ملف": "opentimelineio.adapters.otioz.read_from_file",
    "وبينتيميلينيو_ادابتيرس_وتيوز_اكتب_إلى_ملف": "opentimelineio.adapters.otioz.write_to_file",
    "وبينتيميلينيو_الجوريثمس_تراك_الجو_تراك_تريميد_إلى_مدى": "opentimelineio.algorithms.track_algo.track_trimmed_to_range",
    "وبينتيميلينيو_الجوريثمس_تراك_الجو_تراك_ويث_يكسبانديد_ترانسيتيونس": "opentimelineio.algorithms.track_algo.track_with_expanded_transitions",
    "وبينتيميلينيو_الجوريثمس_تيميلين_الجو_تيميلين_تريميد_إلى_مدى": "opentimelineio.algorithms.timeline_algo.timeline_trimmed_to_range",
    "وبينتيميلينيو_الجوريثمس_ستاك_الجو_توب_كليب_عند_وقت": "opentimelineio.algorithms.stack_algo.top_clip_at_time",
    "وبينتيميلينيو_الجوريثمس_صفّي_فيلتيريد_كومبوسيتيون": "opentimelineio.algorithms.filter.filtered_composition",
    "وبينتيميلينيو_الجوريثمس_صفّي_فيلتيريد_ويث_تسلسل_كونتيكست": "opentimelineio.algorithms.filter.filtered_with_sequence_context",
    "وبينتيميلينيو_بلوجينس_بيثون_بلوجين_بلوجين_معلومات_طبّق": "opentimelineio.plugins.python_plugin.plugin_info_map",
    "وبينتيميلينيو_بلوجينس_بيثون_بلوجين_بيثون_بلوجين": "opentimelineio.plugins.python_plugin.PythonPlugin",
    "وبينتيميلينيو_بلوجينس_بيثون_بلوجين_بيثون_بلوجين_بلوجين_معلومات_طبّق": "opentimelineio.plugins.python_plugin.PythonPlugin.plugin_info_map",
    "وبينتيميلينيو_بلوجينس_بيثون_بلوجين_بيثون_بلوجين_مودول": "opentimelineio.plugins.python_plugin.PythonPlugin.module",
    "وبينتيميلينيو_بلوجينس_بيثون_بلوجين_بيثون_بلوجين_مودول_ابس_مسار": "opentimelineio.plugins.python_plugin.PythonPlugin.module_abs_path",
    "وبينتيميلينيو_بلوجينس_مانيفيست_اكتيف_مانيفيست": "opentimelineio.plugins.manifest.ActiveManifest",
    "وبينتيميلينيو_بلوجينس_مانيفيست_بلوجين_ينتري_بوينتس": "opentimelineio.plugins.manifest.plugin_entry_points",
    "وبينتيميلينيو_بلوجينس_مانيفيست_حمّل_مانيفيست": "opentimelineio.plugins.manifest.load_manifest",
    "وبينتيميلينيو_بلوجينس_مانيفيست_مانيفيست": "opentimelineio.plugins.manifest.Manifest",
    "وبينتيميلينيو_بلوجينس_مانيفيست_مانيفيست_ادابتير_مودول_فروم_اسم": "opentimelineio.plugins.manifest.Manifest.adapter_module_from_name",
    "وبينتيميلينيو_بلوجينس_مانيفيست_مانيفيست_ادابتير_مودول_فروم_سوفيكس": "opentimelineio.plugins.manifest.Manifest.adapter_module_from_suffix",
    "وبينتيميلينيو_بلوجينس_مانيفيست_مانيفيست_ستشيماديف_مودول_فروم_اسم": "opentimelineio.plugins.manifest.Manifest.schemadef_module_from_name",
    "وبينتيميلينيو_بلوجينس_مانيفيست_مانيفيست_فروم_اسم": "opentimelineio.plugins.manifest.Manifest.from_name",
    "وبينتيميلينيو_بلوجينس_مانيفيست_مانيفيست_فروم_فيليباث": "opentimelineio.plugins.manifest.Manifest.from_filepath",
    "وبينتيميلينيو_بلوجينس_مانيفيست_مانيفيست_فروم_ملف": "opentimelineio.plugins.manifest.manifest_from_file",
    "وبينتيميلينيو_بلوجينس_مانيفيست_مانيفيست_فروم_نص": "opentimelineio.plugins.manifest.manifest_from_string",
    "وبينتيميلينيو_بلوجينس_مانيفيست_مانيفيست_مدّد": "opentimelineio.plugins.manifest.Manifest.extend",
    "وبينتيميلينيو_تيست_وتيلس_OTIO_اسيرتيونس": "opentimelineio.test_utils.OTIOAssertions",
    "وبينتيميلينيو_تيست_وتيلس_OTIO_اسيرتيونس_اسيرت_جسون_يكوال": "opentimelineio.test_utils.OTIOAssertions.assertJsonEqual",
    "وبينتيميلينيو_تيست_وتيلس_OTIO_اسيرتيونس_اسيرت_هل_OTIO_يكويفالينت_إلى": "opentimelineio.test_utils.OTIOAssertions.assertIsOTIOEquivalentTo",
    "وبينتيميلينيو_ستشيما_تيميلين_فروم_كليبس": "opentimelineio.schema.timeline_from_clips",
    "وبينتيميلينيو_ستشيما_ستشيماديف_افيلابل_ستشيماديف_ناميس": "opentimelineio.schema.schemadef.available_schemadef_names",
    "وبينتيميلينيو_ستشيما_ستشيماديف_ستشيما_ديف": "opentimelineio.schema.schemadef.SchemaDef",
    "وبينتيميلينيو_ستشيما_ستشيماديف_ستشيما_ديف_بلوجين_معلومات_طبّق": "opentimelineio.schema.schemadef.SchemaDef.plugin_info_map",
    "وبينتيميلينيو_ستشيما_ستشيماديف_ستشيما_ديف_مودول": "opentimelineio.schema.schemadef.SchemaDef.module",
    "وبينتيميلينيو_ستشيما_ستشيماديف_فروم_اسم": "opentimelineio.schema.schemadef.from_name",
    "وبينتيميلينيو_ستشيما_ستشيماديف_مودول_فروم_اسم": "opentimelineio.schema.schemadef.module_from_name",
    "وبينتيميلينيو_فيرسيونينج_فول_طبّق": "opentimelineio.versioning.full_map",
    "وبينتيميلينيو_فيرسيونينج_فيتش_طبّق": "opentimelineio.versioning.fetch_map",
    "وبينتيميلينيو_كور_دونجراد_فونكتيون_فروم": "opentimelineio.core.downgrade_function_from",
    "وبينتيميلينيو_كور_ديبريكاتيد_فيلد": "opentimelineio.core.deprecated_field",
    "وبينتيميلينيو_كور_ريجيستير_نوع": "opentimelineio.core.register_type",
    "وبينتيميلينيو_كور_سيرياليز_جسون_إلى_ملف": "opentimelineio.core.serialize_json_to_file",
    "وبينتيميلينيو_كور_سيرياليز_جسون_إلى_نص": "opentimelineio.core.serialize_json_to_string",
    "وبينتيميلينيو_كور_سيرياليزابل_فيلد": "opentimelineio.core.serializable_field",
    "وبينتيميلينيو_كور_وبجراد_فونكتيون_فور": "opentimelineio.core.upgrade_function_for",
    "وبينتيميلينيو_كونسول_اوتوجين_بلوجين_دوكومينتاتيون_جينيرات_اند_اكتب_دوكومينتاتيون_بلوجينس": "opentimelineio.console.autogen_plugin_documentation.generate_and_write_documentation_plugins",
    "وبينتيميلينيو_كونسول_اوتوجين_بلوجين_دوكومينتاتيون_مين": "opentimelineio.console.autogen_plugin_documentation.main",
    "وبينتيميلينيو_كونسول_اوتوجين_سيرياليزيد_داتاموديل_جينيرات_اند_اكتب_دوكومينتاتيون": "opentimelineio.console.autogen_serialized_datamodel.generate_and_write_documentation",
    "وبينتيميلينيو_كونسول_اوتوجين_سيرياليزيد_داتاموديل_مين": "opentimelineio.console.autogen_serialized_datamodel.main",
    "وبينتيميلينيو_كونسول_اوتوجين_فيرسيون_طبّق_جينيرات_كور_فيرسيون_طبّق": "opentimelineio.console.autogen_version_map.generate_core_version_map",
    "وبينتيميلينيو_كونسول_اوتوجين_فيرسيون_طبّق_مين": "opentimelineio.console.autogen_version_map.main",
    "وبينتيميلينيو_كونسول_كونسول_وتيلس_ارج_قائمة_إلى_طبّق": "opentimelineio.console.console_utils.arg_list_to_map",
    "وبينتيميلينيو_كونسول_كونسول_وتيلس_ميديا_لينكير_اسم": "opentimelineio.console.console_utils.media_linker_name",
    "وبينتيميلينيو_كونسول_وتيوبلوجينفو_مين": "opentimelineio.console.otiopluginfo.main",
    "وبينتيميلينيو_كونسول_وتيوتول_احذف_ميتاداتا_مفتاح": "opentimelineio.console.otiotool.remove_metadata_key",
    "وبينتيميلينيو_كونسول_وتيوتول_اقرأ_ينبوتس": "opentimelineio.console.otiotool.read_inputs",
    "وبينتيميلينيو_كونسول_وتيوتول_اكتب_اوتبوت": "opentimelineio.console.otiotool.write_output",
    "وبينتيميلينيو_كونسول_وتيوتول_انسخ_ميديا": "opentimelineio.console.otiotool.copy_media",
    "وبينتيميلينيو_كونسول_وتيوتول_انسخ_ميديا_إلى_فولدير": "opentimelineio.console.otiotool.copy_media_to_folder",
    "وبينتيميلينيو_كونسول_وتيوتول_بارس_ارجومينتس": "opentimelineio.console.otiotool.parse_arguments",
    "وبينتيميلينيو_كونسول_وتيوتول_برينت_تيميلين_إحصاءات": "opentimelineio.console.otiotool.print_timeline_stats",
    "وبينتيميلينيو_كونسول_وتيوتول_تريم_تيميلين": "opentimelineio.console.otiotool.trim_timeline",
    "وبينتيميلينيو_كونسول_وتيوتول_ريداكت_تيميلين": "opentimelineio.console.otiotool.redact_timeline",
    "وبينتيميلينيو_كونسول_وتيوتول_ريلينك_حسب_اسم": "opentimelineio.console.otiotool.relink_by_name",
    "وبينتيميلينيو_كونسول_وتيوتول_ستاك_تيميلينيس": "opentimelineio.console.otiotool.stack_timelines",
    "وبينتيميلينيو_كونسول_وتيوتول_سطّح_تيميلين": "opentimelineio.console.otiotool.flatten_timeline",
    "وبينتيميلينيو_كونسول_وتيوتول_سوماريز_تيميلين": "opentimelineio.console.otiotool.summarize_timeline",
    "وبينتيميلينيو_كونسول_وتيوتول_صفّي_تراكس": "opentimelineio.console.otiotool.filter_tracks",
    "وبينتيميلينيو_كونسول_وتيوتول_صفّي_ترانسيتيونس": "opentimelineio.console.otiotool.filter_transitions",
    "وبينتيميلينيو_كونسول_وتيوتول_صفّي_كليبس": "opentimelineio.console.otiotool.filter_clips",
    "وبينتيميلينيو_كونسول_وتيوتول_صفّي_يفيكتس": "opentimelineio.console.otiotool.filter_effects",
    "وبينتيميلينيو_كونسول_وتيوتول_كونكاتينات_تيميلينيس": "opentimelineio.console.otiotool.concatenate_timelines",
    "وبينتيميلينيو_كونسول_وتيوتول_كيب_فقط_اوديو_تراكس": "opentimelineio.console.otiotool.keep_only_audio_tracks",
    "وبينتيميلينيو_كونسول_وتيوتول_كيب_فقط_فيديو_تراكس": "opentimelineio.console.otiotool.keep_only_video_tracks",
    "وبينتيميلينيو_كونسول_وتيوتول_مين": "opentimelineio.console.otiotool.main",
    "وبينتيميلينيو_كونسول_وتيوتول_وقت_فروم_نص": "opentimelineio.console.otiotool.time_from_string",
    "وبينتيميلينيو_كونسول_وتيوتول_ينسبيكت_تيميلينيس": "opentimelineio.console.otiotool.inspect_timelines",
    "وبينتيميلينيو_كونسول_وتيوستات_حالة_تشيك": "opentimelineio.console.otiostat.stat_check",
    "وبينتيميلينيو_كونسول_وتيوستات_مين": "opentimelineio.console.otiostat.main",
    "وبينتيميلينيو_كونسول_وتيوكات_مين": "opentimelineio.console.otiocat.main",
    "وبينتيميلينيو_كونسول_وتيوكونفيرت_مين": "opentimelineio.console.otioconvert.main",
    "وبينتيميلينيو_ميديا_لينكير_افتراضي_ميديا_لينكير": "opentimelineio.media_linker.default_media_linker",
    "وبينتيميلينيو_ميديا_لينكير_افيلابل_ميديا_لينكير_ناميس": "opentimelineio.media_linker.available_media_linker_names",
    "وبينتيميلينيو_ميديا_لينكير_فروم_اسم": "opentimelineio.media_linker.from_name",
    "وبينتيميلينيو_ميديا_لينكير_لينكيد_ميديا_ريفيرينك": "opentimelineio.media_linker.linked_media_reference",
    "وبينتيميلينيو_ميديا_لينكير_ميديا_لينكير": "opentimelineio.media_linker.MediaLinker",
    "وبينتيميلينيو_ميديا_لينكير_ميديا_لينكير_بلوجين_معلومات_طبّق": "opentimelineio.media_linker.MediaLinker.plugin_info_map",
    "وبينتيميلينيو_ميديا_لينكير_ميديا_لينكير_لينك_ميديا_ريفيرينك": "opentimelineio.media_linker.MediaLinker.link_media_reference",
    "وبينتيميلينيو_ميديا_لينكير_ميديا_لينكير_هل_افتراضي_لينكير": "opentimelineio.media_linker.MediaLinker.is_default_linker",
    "وبينتيميلينيو_ميديا_لينكير_ميديا_لينكينج_بوليسي": "opentimelineio.media_linker.MediaLinkingPolicy",
    "وبينتيميلينيو_هوكس_افيلابل_هوكسكريبت_ناميس": "opentimelineio.hooks.available_hookscript_names",
    "وبينتيميلينيو_هوكس_افيلابل_هوكسكريبتس": "opentimelineio.hooks.available_hookscripts",
    "وبينتيميلينيو_هوكس_سكريبتس_اتاتشيد_إلى": "opentimelineio.hooks.scripts_attached_to",
    "وبينتيميلينيو_هوكس_شغّل": "opentimelineio.hooks.run",
    "وبينتيميلينيو_هوكس_ناميس": "opentimelineio.hooks.names",
    "وبينتيميلينيو_هوكس_هوك_سكريبت": "opentimelineio.hooks.HookScript",
    "وبينتيميلينيو_هوكس_هوك_سكريبت_شغّل": "opentimelineio.hooks.HookScript.run",
    "وبينتيميلينيو_وبينتيم_إلى_تيميكود": "opentimelineio.opentime.to_timecode",
    "وبينتيميلينيو_وبينتيم_إلى_ثوانٍ": "opentimelineio.opentime.to_seconds",
    "وبينتيميلينيو_وبينتيم_إلى_فراميس": "opentimelineio.opentime.to_frames",
    "وبينتيميلينيو_وبينتيم_إلى_نيريست_تيميكود": "opentimelineio.opentime.to_nearest_timecode",
    "وبينتيميلينيو_وبينتيم_إلى_وقت_نص": "opentimelineio.opentime.to_time_string",
    "وبينتيميلينيو_ورل_وتيلس_فيليباث_فروم_ورل": "opentimelineio.url_utils.filepath_from_url",
    "وبينتيميلينيو_ورل_وتيلس_ورل_فروم_فيليباث": "opentimelineio.url_utils.url_from_filepath",
    "وبينتيميلينيو_يكسيبتيونس_ادابتير_دويسنت_سوبورت_فونكتيون_خطأ": "opentimelineio.exceptions.AdapterDoesntSupportFunctionError",
    "وبينتيميلينيو_يكسيبتيونس_ترانسيتيون_فولوينج_A_ترانسيتيون_خطأ": "opentimelineio.exceptions.TransitionFollowingATransitionError",
    "وبينتيميلينيو_يكسيبتيونس_ريدينج_نوت_سوبورتيد_خطأ": "opentimelineio.exceptions.ReadingNotSupportedError",
    "وبينتيميلينيو_يكسيبتيونس_كانوت_تريم_ترانسيتيونس_خطأ": "opentimelineio.exceptions.CannotTrimTransitionsError",
    "وبينتيميلينيو_يكسيبتيونس_كاولد_نوت_اقرأ_ملف_خطأ": "opentimelineio.exceptions.CouldNotReadFileError",
    "وبينتيميلينيو_يكسيبتيونس_ميسكونفيجوريد_بلوجين_خطأ": "opentimelineio.exceptions.MisconfiguredPluginError",
    "وبينتيميلينيو_يكسيبتيونس_نو_افتراضي_ميديا_لينكير_خطأ": "opentimelineio.exceptions.NoDefaultMediaLinkerError",
    "وبينتيميلينيو_يكسيبتيونس_نو_كنون_ادابتير_فور_يكستينسيون_خطأ": "opentimelineio.exceptions.NoKnownAdapterForExtensionError",
    "وبينتيميلينيو_يكسيبتيونس_نوت_سوبورتيد_خطأ": "opentimelineio.exceptions.NotSupportedError",
    "وبينتيميلينيو_يكسيبتيونس_وريتينج_نوت_سوبورتيد_خطأ": "opentimelineio.exceptions.WritingNotSupportedError",
    "وبينتيميلينيو_يكسيبتيونس_ينستانسينج_نوت_الويد_خطأ": "opentimelineio.exceptions.InstancingNotAllowedError",
    "وبينتيميلينيو_يكسيبتيونس_ينفاليد_سيرياليزابل_لابيل_خطأ": "opentimelineio.exceptions.InvalidSerializableLabelError",
    "وبينتيميلينيو_يكسيبتيونس_ينفاليد_ينفيرونمينت_فاريابل_خطأ": "opentimelineio.exceptions.InvalidEnvironmentVariableError",
}

OPENTIMELINEIO_CONSTS = {
    "وبينتيميلينيو_ادابتيرس_ملف_بوندل_وتيلس_بوندل_DIR_NAME": "opentimelineio.adapters.file_bundle_utils.BUNDLE_DIR_NAME",
    "وبينتيميلينيو_ادابتيرس_ملف_بوندل_وتيلس_بوندل_بليليست_PATH": "opentimelineio.adapters.file_bundle_utils.BUNDLE_PLAYLIST_PATH",
    "وبينتيميلينيو_ادابتيرس_ملف_بوندل_وتيلس_بوندل_فيرسيون": "opentimelineio.adapters.file_bundle_utils.BUNDLE_VERSION",
    "وبينتيميلينيو_ادابتيرس_ملف_بوندل_وتيلس_بوندل_فيرسيون_FILE": "opentimelineio.adapters.file_bundle_utils.BUNDLE_VERSION_FILE",
    "وبينتيميلينيو_كونسول_اوتوجين_بلوجين_دوكومينتاتيون_ALL_بلوجينس_TEXT": "opentimelineio.console.autogen_plugin_documentation.ALL_PLUGINS_TEXT",
    "وبينتيميلينيو_كونسول_اوتوجين_بلوجين_دوكومينتاتيون_LOCAL_مانيفيست_تيمبلات": "opentimelineio.console.autogen_plugin_documentation.LOCAL_MANIFEST_TEMPLATE",
    "وبينتيميلينيو_كونسول_اوتوجين_بلوجين_دوكومينتاتيون_PATH_SEP": "opentimelineio.console.autogen_plugin_documentation.PATH_SEP",
    "وبينتيميلينيو_كونسول_اوتوجين_بلوجين_دوكومينتاتيون_ادابتير_تيمبلات": "opentimelineio.console.autogen_plugin_documentation.ADAPTER_TEMPLATE",
    "وبينتيميلينيو_كونسول_اوتوجين_بلوجين_دوكومينتاتيون_بلوجين_تيمبلات": "opentimelineio.console.autogen_plugin_documentation.PLUGIN_TEMPLATE",
    "وبينتيميلينيو_كونسول_اوتوجين_بلوجين_دوكومينتاتيون_بوبليك_ONLY_TEXT": "opentimelineio.console.autogen_plugin_documentation.PUBLIC_ONLY_TEXT",
    "وبينتيميلينيو_كونسول_اوتوجين_بلوجين_دوكومينتاتيون_دوكومينت_هيدير": "opentimelineio.console.autogen_plugin_documentation.DOCUMENT_HEADER",
    "وبينتيميلينيو_كونسول_اوتوجين_بلوجين_دوكومينتاتيون_ستشيماديف_تيمبلات": "opentimelineio.console.autogen_plugin_documentation.SCHEMADEF_TEMPLATE",
    "وبينتيميلينيو_كونسول_اوتوجين_بلوجين_دوكومينتاتيون_مانيفيست_كونتينت_تيمبلات": "opentimelineio.console.autogen_plugin_documentation.MANIFEST_CONTENT_TEMPLATE",
    "وبينتيميلينيو_كونسول_اوتوجين_سيرياليزيد_داتاموديل_CLASS_هيدير_ONLY_فيلدس": "opentimelineio.console.autogen_serialized_datamodel.CLASS_HEADER_ONLY_FIELDS",
    "وبينتيميلينيو_كونسول_اوتوجين_سيرياليزيد_داتاموديل_CLASS_هيدير_WITH_DOCS": "opentimelineio.console.autogen_serialized_datamodel.CLASS_HEADER_WITH_DOCS",
    "وبينتيميلينيو_كونسول_اوتوجين_سيرياليزيد_داتاموديل_PROP_هيدير": "opentimelineio.console.autogen_serialized_datamodel.PROP_HEADER",
    "وبينتيميلينيو_كونسول_اوتوجين_سيرياليزيد_داتاموديل_PROP_هيدير_NO_HELP": "opentimelineio.console.autogen_serialized_datamodel.PROP_HEADER_NO_HELP",
    "وبينتيميلينيو_كونسول_اوتوجين_سيرياليزيد_داتاموديل_دوكومينت_هيدير": "opentimelineio.console.autogen_serialized_datamodel.DOCUMENT_HEADER",
    "وبينتيميلينيو_كونسول_اوتوجين_سيرياليزيد_داتاموديل_فيلدس_ONLY_هيدير": "opentimelineio.console.autogen_serialized_datamodel.FIELDS_ONLY_HEADER",
    "وبينتيميلينيو_كونسول_اوتوجين_سيرياليزيد_داتاموديل_مودول_هيدير": "opentimelineio.console.autogen_serialized_datamodel.MODULE_HEADER",
    "وبينتيميلينيو_كونسول_اوتوجين_فيرسيون_طبّق_LABEL_MAP_تيمبلات": "opentimelineio.console.autogen_version_map.LABEL_MAP_TEMPLATE",
    "وبينتيميلينيو_كونسول_اوتوجين_فيرسيون_طبّق_MAP_ITEM_تيمبلات": "opentimelineio.console.autogen_version_map.MAP_ITEM_TEMPLATE",
    "وبينتيميلينيو_كونسول_اوتوجين_فيرسيون_طبّق_يندينت": "opentimelineio.console.autogen_version_map.INDENT",
}

IMPORT_MODULES = ['opentimelineio', 'opentimelineio.adapters', 'opentimelineio.adapters.adapter', 'opentimelineio.adapters.file_bundle_utils', 'opentimelineio.adapters.otio_json', 'opentimelineio.adapters.otiod', 'opentimelineio.adapters.otioz', 'opentimelineio.algorithms.filter', 'opentimelineio.algorithms.stack_algo', 'opentimelineio.algorithms.timeline_algo', 'opentimelineio.algorithms.track_algo', 'opentimelineio.console.autogen_plugin_documentation', 'opentimelineio.console.autogen_serialized_datamodel', 'opentimelineio.console.autogen_version_map', 'opentimelineio.console.console_utils', 'opentimelineio.console.otiocat', 'opentimelineio.console.otioconvert', 'opentimelineio.console.otiopluginfo', 'opentimelineio.console.otiostat', 'opentimelineio.console.otiotool', 'opentimelineio.core', 'opentimelineio.exceptions', 'opentimelineio.hooks', 'opentimelineio.media_linker', 'opentimelineio.opentime', 'opentimelineio.plugins.manifest', 'opentimelineio.plugins.python_plugin', 'opentimelineio.schema', 'opentimelineio.schema.schemadef', 'opentimelineio.test_utils', 'opentimelineio.url_utils', 'opentimelineio.versioning']
IMPORT_CHECK = r"(?<![\w.])(?:opentimelineio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENTIMELINEIO_HELP = [
    "# opentimelineio - مكتبة opentimelineio للغة APL",
]

_OPENTIMELINEIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _opentimelineio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENTIMELINEIO_CONSTS:
        return OPENTIMELINEIO_CONSTS[word]
    if word in OPENTIMELINEIO_FUNCS:
        return OPENTIMELINEIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENTIMELINEIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENTIMELINEIO_TOKEN.sub(_opentimelineio_replace, text)
