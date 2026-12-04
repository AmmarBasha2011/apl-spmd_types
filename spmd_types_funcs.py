"""مولّد تلقائياً — مكتبة spmd_types لـ APL.

مكتبة spmd_types للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية spmd_types، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPMD_TYPES_FUNCS = {
    "سبمد_أنواع_أنواع_D_تينسور_بروباجاتيون_خطأ": "spmd_types.types.DTensorPropagationError",
    "سبمد_أنواع_أنواع_إلى_لوكال_نوع": "spmd_types.types.to_local_type",
    "سبمد_أنواع_أنواع_بير_ميش_اكسيس_سبمد_أنواع_ارج": "spmd_types.types.PerMeshAxisSpmdTypesArg",
    "سبمد_أنواع_أنواع_بير_ميش_اكسيس_سبمد_أنواع_ارج_عناصر": "spmd_types.types.PerMeshAxisSpmdTypesArg.items",
    "سبمد_أنواع_أنواع_بير_ميش_اكسيس_لوكال_سبمد_نوع": "spmd_types.types.PerMeshAxisLocalSpmdType",
    "سبمد_أنواع_أنواع_بير_ميش_اكسيس_لوكال_سبمد_نوع_باكوارد_نوع": "spmd_types.types.PerMeshAxisLocalSpmdType.backward_type",
    "سبمد_أنواع_أنواع_تينسور_شاردينج": "spmd_types.types.TensorSharding",
    "سبمد_أنواع_أنواع_ريديستريبوت_خطأ": "spmd_types.types.RedistributeError",
    "سبمد_أنواع_أنواع_سبمد_نوع": "spmd_types.types.SpmdType",
    "سبمد_أنواع_أنواع_سبمد_نوع_خطأ": "spmd_types.types.SpmdTypeError",
    "سبمد_أنواع_أنواع_شارد": "spmd_types.types.Shard",
    "سبمد_أنواع_أنواع_شارد_أنواع_إلى_قسّم_سبيك": "spmd_types.types.shard_types_to_partition_spec",
    "سبمد_أنواع_أنواع_شارد_باكوارد_نوع": "spmd_types.types.Shard.backward_type",
    "سبمد_أنواع_أنواع_فورمات_اكسيس": "spmd_types.types.format_axis",
    "سبمد_أنواع_أنواع_قسّم_سبيك": "spmd_types.types.PartitionSpec",
    "سبمد_أنواع_أنواع_قسّم_سبيك_إلى_شارد_أنواع": "spmd_types.types.partition_spec_to_shard_types",
    "سبمد_أنواع_أنواع_قسّم_سبيك_اكسيس_ويث_قسّم_سبيك": "spmd_types.types.PartitionSpec.axes_with_partition_spec",
    "سبمد_أنواع_أنواع_قسّم_سبيك_جلب_شارد": "spmd_types.types.partition_spec_get_shard",
    "سبمد_أنواع_أنواع_نورماليز_اكسيس": "spmd_types.types.normalize_axis",
    "سبمد_أنواع_أنواع_نورماليز_ديم_شاردينج": "spmd_types.types.normalize_dim_sharding",
    "سبمد_أنواع_أنواع_نورماليز_قسّم_سبيك": "spmd_types.types.normalize_partition_spec",
    "سبمد_أنواع_أنواع_نورماليز_لوكال_نوع": "spmd_types.types.normalize_local_type",
    "سبمد_أنواع_أنواع_نورماليز_ميش": "spmd_types.types.normalize_mesh",
    "سبمد_أنواع_روليتشيك_رول_تشيك_خطأ": "spmd_types.rulecheck.RuleCheckError",
    "سبمد_أنواع_روليتشيك_رول_تشيك_ريبورت": "spmd_types.rulecheck.RuleCheckReport",
    "سبمد_أنواع_روليتشيك_رول_تشيك_ريجيكتيون": "spmd_types.rulecheck.RuleCheckRejection",
    "سبمد_أنواع_روليتشيك_روليتشيك": "spmd_types.rulecheck.rulecheck",
    "سبمد_أنواع_روليس_اوتبوت": "spmd_types.rules.output",
    "سبمد_أنواع_روليس_بيند_فوروارد_ارجس": "spmd_types.rules.bind_forward_args",
    "سبمد_أنواع_روليس_ريدوك_سكاتير": "spmd_types.rules.reduce_scatter",
    "سبمد_أنواع_روليس_رينتيربريت": "spmd_types.rules.reinterpret",
    "سبمد_أنواع_روليس_شغّل_تيبيتشيك": "spmd_types.rules.run_typecheck",
    "سبمد_أنواع_روليس_كل_إلى_كل": "spmd_types.rules.all_to_all",
    "سبمد_أنواع_روليس_كل_جاثير": "spmd_types.rules.all_gather",
    "سبمد_أنواع_روليس_كل_ريدوك": "spmd_types.rules.all_reduce",
    "سبمد_أنواع_روليس_كونفيرت": "spmd_types.rules.convert",
    "سبمد_أنواع_روليس_نديم_ويث_سبمد_نوع": "spmd_types.rules.NdimWithSpmdType",
    "سبمد_أنواع_روليس_هوك_شاب": "spmd_types.rules.hook_shape",
    "سبمد_أنواع_روليس_هوك_كوارجس": "spmd_types.rules.hook_kwargs",
    "سبمد_أنواع_روليس_يجنور": "spmd_types.rules.ignore",
    "سبمد_أنواع_روليس_ينسوم": "spmd_types.rules.einsum",
    "سبمد_أنواع_رونتيم_اسيرت_لوكال_نوع": "spmd_types.runtime.assert_local_type",
    "سبمد_أنواع_رونتيم_اسيرت_لوكال_نوع_ليك": "spmd_types.runtime.assert_local_type_like",
    "سبمد_أنواع_رونتيم_اسيرت_نوع": "spmd_types.runtime.assert_type",
    "سبمد_أنواع_رونتيم_اسيرت_نوع_ليك": "spmd_types.runtime.assert_type_like",
    "سبمد_أنواع_رونتيم_تراك": "spmd_types.runtime.trace",
    "سبمد_أنواع_رونتيم_جلب_قسّم_سبيك": "spmd_types.runtime.get_partition_spec",
    "سبمد_أنواع_رونتيم_ريجيستير_اوتوجراد_فونكتيون": "spmd_types.runtime.register_autograd_function",
    "سبمد_أنواع_رونتيم_ريجيستير_ديكومبوسيتيون": "spmd_types.runtime.register_decomposition",
    "سبمد_أنواع_رونتيم_ريجيستير_نو_تيبيتشيك": "spmd_types.runtime.register_no_typecheck",
    "سبمد_أنواع_رونتيم_رينتيربريت_نو_جراد": "spmd_types.runtime.reinterpret_no_grad",
    "سبمد_أنواع_رونتيم_لوكال": "spmd_types.runtime.local",
    "سبمد_أنواع_رونتيم_لوكال_طبّق": "spmd_types.runtime.local_map",
    "سبمد_أنواع_رونتيم_موتات_نوع": "spmd_types.runtime.mutate_type",
    "سبمد_أنواع_رونتيم_ميرج_أنواع": "spmd_types.runtime.merge_types",
    "سبمد_أنواع_رونتيم_نو_تيبيتشيك": "spmd_types.runtime.no_typecheck",
    "سبمد_أنواع_رونتيم_يملك_لوكال_نوع": "spmd_types.runtime.has_local_type",
}

SPMD_TYPES_CONSTS = {
    "سبمد_أنواع_أنواع_TYPE_تشيكينج": "spmd_types.types.TYPE_CHECKING",
}

IMPORT_MODULES = ['spmd_types', 'spmd_types.rulecheck', 'spmd_types.rules', 'spmd_types.runtime', 'spmd_types.types']
IMPORT_CHECK = r"(?<![\w.])(?:spmd_types)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPMD_TYPES_HELP = [
    "# spmd_types - مكتبة spmd_types للغة APL",
]

_SPMD_TYPES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _spmd_types_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPMD_TYPES_CONSTS:
        return SPMD_TYPES_CONSTS[word]
    if word in SPMD_TYPES_FUNCS:
        return SPMD_TYPES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPMD_TYPES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPMD_TYPES_TOKEN.sub(_spmd_types_replace, text)
