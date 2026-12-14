"""مولّد تلقائياً — مكتبة poetry_multiproject_plugin لـ APL.

مكتبة poetry_multiproject_plugin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية poetry_multiproject_plugin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

POETRY_MULTIPROJECT_PLUGIN_FUNCS = {
    "بويتري_مولتيبروجيكت_بلوجين_بلوجين_مولتي_بروجيكت_بلوجين": "poetry_multiproject_plugin.plugin.MultiProjectPlugin",
    "بويتري_مولتيبروجيكت_بلوجين_بلوجين_مولتي_بروجيكت_بلوجين_فعّل": "poetry_multiproject_plugin.plugin.MultiProjectPlugin.activate",
    "بويتري_مولتيبروجيكت_بلوجين_كوماندس_بويلدبروجيكت_بروجيكت_إنشاء_كوماند_خيارات": "poetry_multiproject_plugin.commands.buildproject.project.create_command_options",
    "بويتري_مولتيبروجيكت_بلوجين_كوماندس_بويلدبروجيكت_بروجيكت_بروجيكت_بويلد_كوماند": "poetry_multiproject_plugin.commands.buildproject.project.ProjectBuildCommand",
    "بويتري_مولتيبروجيكت_بلوجين_كوماندس_بويلدبروجيكت_بروجيكت_بروجيكت_بويلد_كوماند_بريبار_فور_بويلد": "poetry_multiproject_plugin.commands.buildproject.project.ProjectBuildCommand.prepare_for_build",
    "بويتري_مولتيبروجيكت_بلوجين_كوماندس_بويلدبروجيكت_بروجيكت_بروجيكت_بويلد_كوماند_ريوريت_مودوليس": "poetry_multiproject_plugin.commands.buildproject.project.ProjectBuildCommand.rewrite_modules",
    "بويتري_مولتيبروجيكت_بلوجين_كوماندس_بويلدبروجيكت_بروجيكت_بروجيكت_بويلد_كوماند_كوليكت_بروجيكت": "poetry_multiproject_plugin.commands.buildproject.project.ProjectBuildCommand.collect_project",
    "بويتري_مولتيبروجيكت_بلوجين_كوماندس_بويلدبروجيكت_بروجيكت_بروجيكت_بويلد_كوماند_هاندل": "poetry_multiproject_plugin.commands.buildproject.project.ProjectBuildCommand.handle",
    "بويتري_مولتيبروجيكت_بلوجين_كوماندس_تشيكبروجيكت_تشيك_بروجيكت_تشيك_كوماند": "poetry_multiproject_plugin.commands.checkproject.check.ProjectCheckCommand",
    "بويتري_مولتيبروجيكت_بلوجين_كوماندس_تشيكبروجيكت_تشيك_بروجيكت_تشيك_كوماند_بريبار_فور_بويلد": "poetry_multiproject_plugin.commands.checkproject.check.ProjectCheckCommand.prepare_for_build",
    "بويتري_مولتيبروجيكت_بلوجين_كوماندس_تشيكبروجيكت_تشيك_بروجيكت_تشيك_كوماند_كوليكت_بروجيكت": "poetry_multiproject_plugin.commands.checkproject.check.ProjectCheckCommand.collect_project",
    "بويتري_مولتيبروجيكت_بلوجين_كوماندس_تشيكبروجيكت_تشيك_بروجيكت_تشيك_كوماند_هاندل": "poetry_multiproject_plugin.commands.checkproject.check.ProjectCheckCommand.handle",
    "بويتري_مولتيبروجيكت_بلوجين_كوماندس_تشيكبروجيكت_تشيك_شغّل_تشيك": "poetry_multiproject_plugin.commands.checkproject.check.run_check",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_بارسينج_ريوريت_إنشاء_ناميسباك_مسار": "poetry_multiproject_plugin.components.parsing.rewrite.create_namespace_path",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_بارسينج_ريوريت_ريوريت_مودول": "poetry_multiproject_plugin.components.parsing.rewrite.rewrite_module",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_بارسينج_ريوريت_موتات_يمبورت": "poetry_multiproject_plugin.components.parsing.rewrite.mutate_import",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_بارسينج_ريوريت_موتات_يمبورت_فروم": "poetry_multiproject_plugin.components.parsing.rewrite.mutate_import_from",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_بارسينج_ريوريت_موتات_يمبورتس": "poetry_multiproject_plugin.components.parsing.rewrite.mutate_imports",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_بروجيكت_إنشاء_إنشاء_جديد_بروجيكت_ملف": "poetry_multiproject_plugin.components.project.create.create_new_project_file",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_بروجيكت_باكاجيس_انسخ_باكاجيس": "poetry_multiproject_plugin.components.project.packages.copy_packages",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_بروجيكت_باكاجيس_هل_ريلاتيف_مسار": "poetry_multiproject_plugin.components.project.packages.is_relative_path",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_بروجيكت_بريبار_انسخ_بروجيكت": "poetry_multiproject_plugin.components.project.prepare.copy_project",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_بروجيكت_بريبار_جلب_ديستيناتيون": "poetry_multiproject_plugin.components.project.prepare.get_destination",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_بروجيكت_بريبار_جلب_ديستيناتيون_فولدير": "poetry_multiproject_plugin.components.project.prepare.get_destination_folder",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_بروجيكت_بريبار_نورماليز_توب_ناميسباك": "poetry_multiproject_plugin.components.project.prepare.normalize_top_namespace",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_بروجيكت_ديست_انسخ_ديست": "poetry_multiproject_plugin.components.project.dist.copy_dist",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_بروجيكت_كلينوب_احذف_بروجيكت": "poetry_multiproject_plugin.components.project.cleanup.remove_project",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_بروجيكت_كلينوب_احذف_ملف": "poetry_multiproject_plugin.components.project.cleanup.remove_file",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_بروجيكت_كوبينج_انسخ_تري": "poetry_multiproject_plugin.components.project.copying.copy_tree",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_تشيك_ميبي_تشيكير_تشيك_فور_يرورس": "poetry_multiproject_plugin.components.check.mypy_checker.check_for_errors",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_تشيك_ميبي_تشيكير_شغّل": "poetry_multiproject_plugin.components.check.mypy_checker.run",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_تشيك_ميبي_تشيكير_نافيجات_إلى": "poetry_multiproject_plugin.components.check.mypy_checker.navigate_to",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_تشيك_ميبي_تشيكير_ينستال": "poetry_multiproject_plugin.components.check.mypy_checker.install",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_تومل_اقرأ_بارس_استثناء_باتيرن": "poetry_multiproject_plugin.components.toml.read.parse_exclude_pattern",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_تومل_اقرأ_بارس_استثناء_باتيرنس": "poetry_multiproject_plugin.components.toml.read.parse_exclude_patterns",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_تومل_اقرأ_بارس_استثناء_مسار": "poetry_multiproject_plugin.components.toml.read.parse_exclude_path",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_تومل_اقرأ_باكاج_باثس": "poetry_multiproject_plugin.components.toml.read.package_paths",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_تومل_اقرأ_بروجيكت_اسم": "poetry_multiproject_plugin.components.toml.read.project_name",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_تومل_اقرأ_تومل": "poetry_multiproject_plugin.components.toml.read.toml",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_تومل_اقرأ_جلب_استثناء_باتيرنس": "poetry_multiproject_plugin.components.toml.read.get_exclude_patterns",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_تومل_باكاجيس_إنشاء_مسار_بيانات": "poetry_multiproject_plugin.components.toml.packages.create_path_data",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_تومل_باكاجيس_اربط_باكاج_باثس": "poetry_multiproject_plugin.components.toml.packages.join_package_paths",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_تومل_باكاجيس_باكاجيس_إلى_باثس": "poetry_multiproject_plugin.components.toml.packages.packages_to_paths",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_تومل_جينيرات_إلى_تضمين": "poetry_multiproject_plugin.components.toml.generate.to_include",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_تومل_جينيرات_إلى_فاليد_ديست_باكاجيس": "poetry_multiproject_plugin.components.toml.generate.to_valid_dist_packages",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_تومل_جينيرات_إلى_فاليد_ينتري": "poetry_multiproject_plugin.components.toml.generate.to_valid_entry",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_تومل_جينيرات_بارس_نس_فروم_ريلاتيف_باكاج_ينكلوديس": "poetry_multiproject_plugin.components.toml.generate.parse_ns_from_relative_package_includes",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_تومل_جينيرات_جينيرات_فاليد_ديست_بروجيكت_ملف": "poetry_multiproject_plugin.components.toml.generate.generate_valid_dist_project_file",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_تومل_جينيرات_ريلاتيف_إلى_لوكال": "poetry_multiproject_plugin.components.toml.generate.relative_to_local",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_تومل_جينيرات_هل_ريلاتيف": "poetry_multiproject_plugin.components.toml.generate.is_relative",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_تومل_جينيرات_يكستراكت_توب_ناميسباك": "poetry_multiproject_plugin.components.toml.generate.extract_top_namespace",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_ديبس_ينستالير_شغّل_ينستال_كوماند": "poetry_multiproject_plugin.components.deps.installer.run_install_command",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_ديبس_ينستالير_نافيجات_إلى": "poetry_multiproject_plugin.components.deps.installer.navigate_to",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_ديبس_ينستالير_ينستال_ديبس": "poetry_multiproject_plugin.components.deps.installer.install_deps",
    "بويتري_مولتيبروجيكت_بلوجين_كومبونينتس_ديبس_ينستالير_ينسور_ريوسابل_فينف": "poetry_multiproject_plugin.components.deps.installer.ensure_reusable_venv",
}

POETRY_MULTIPROJECT_PLUGIN_CONSTS = {
}

IMPORT_MODULES = ['poetry_multiproject_plugin', 'poetry_multiproject_plugin.commands.buildproject.project', 'poetry_multiproject_plugin.commands.checkproject.check', 'poetry_multiproject_plugin.components.check.mypy_checker', 'poetry_multiproject_plugin.components.deps.installer', 'poetry_multiproject_plugin.components.parsing.rewrite', 'poetry_multiproject_plugin.components.project.cleanup', 'poetry_multiproject_plugin.components.project.copying', 'poetry_multiproject_plugin.components.project.create', 'poetry_multiproject_plugin.components.project.dist', 'poetry_multiproject_plugin.components.project.packages', 'poetry_multiproject_plugin.components.project.prepare', 'poetry_multiproject_plugin.components.toml.generate', 'poetry_multiproject_plugin.components.toml.packages', 'poetry_multiproject_plugin.components.toml.read', 'poetry_multiproject_plugin.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:poetry_multiproject_plugin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

POETRY_MULTIPROJECT_PLUGIN_HELP = [
    "# poetry_multiproject_plugin - مكتبة poetry_multiproject_plugin للغة APL",
]

_POETRY_MULTIPROJECT_PLUGIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _poetry_multiproject_plugin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in POETRY_MULTIPROJECT_PLUGIN_CONSTS:
        return POETRY_MULTIPROJECT_PLUGIN_CONSTS[word]
    if word in POETRY_MULTIPROJECT_PLUGIN_FUNCS:
        return POETRY_MULTIPROJECT_PLUGIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def POETRY_MULTIPROJECT_PLUGIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _POETRY_MULTIPROJECT_PLUGIN_TOKEN.sub(_poetry_multiproject_plugin_replace, text)
