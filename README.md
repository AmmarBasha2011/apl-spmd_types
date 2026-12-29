Last updated: 2026-12-04

# مكتبة spmd_types للغة APL

مكتبة spmd_types للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `spmd_types`.

## التثبيت

```
عمار مكتبة تحميل spmd_types
```

أو من داخل مشروعك:

```apl
استورد spmd_types
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `spmd_types`، فلازم تكون متسطبة:

```
pip install spmd_types
```

## الكلمات اللي بتضيفها

**58 عنصراً عربياً** (الدوال: 57، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سبمد_أنواع_أنواع_D_تينسور_بروباجاتيون_خطأ` | `spmd_types.types.DTensorPropagationError` | دالة |
| `سبمد_أنواع_أنواع_إلى_لوكال_نوع` | `spmd_types.types.to_local_type` | دالة |
| `سبمد_أنواع_أنواع_بير_ميش_اكسيس_سبمد_أنواع_ارج` | `spmd_types.types.PerMeshAxisSpmdTypesArg` | دالة |
| `سبمد_أنواع_أنواع_بير_ميش_اكسيس_سبمد_أنواع_ارج_عناصر` | `spmd_types.types.PerMeshAxisSpmdTypesArg.items` | دالة |
| `سبمد_أنواع_أنواع_بير_ميش_اكسيس_لوكال_سبمد_نوع` | `spmd_types.types.PerMeshAxisLocalSpmdType` | دالة |
| `سبمد_أنواع_أنواع_بير_ميش_اكسيس_لوكال_سبمد_نوع_باكوارد_نوع` | `spmd_types.types.PerMeshAxisLocalSpmdType.backward_type` | دالة |
| `سبمد_أنواع_أنواع_تينسور_شاردينج` | `spmd_types.types.TensorSharding` | دالة |
| `سبمد_أنواع_أنواع_ريديستريبوت_خطأ` | `spmd_types.types.RedistributeError` | دالة |
| `سبمد_أنواع_أنواع_سبمد_نوع` | `spmd_types.types.SpmdType` | دالة |
| `سبمد_أنواع_أنواع_سبمد_نوع_خطأ` | `spmd_types.types.SpmdTypeError` | دالة |
| `سبمد_أنواع_أنواع_شارد` | `spmd_types.types.Shard` | دالة |
| `سبمد_أنواع_أنواع_شارد_أنواع_إلى_قسّم_سبيك` | `spmd_types.types.shard_types_to_partition_spec` | دالة |
| `سبمد_أنواع_أنواع_شارد_باكوارد_نوع` | `spmd_types.types.Shard.backward_type` | دالة |
| `سبمد_أنواع_أنواع_فورمات_اكسيس` | `spmd_types.types.format_axis` | دالة |
| `سبمد_أنواع_أنواع_قسّم_سبيك` | `spmd_types.types.PartitionSpec` | دالة |
| `سبمد_أنواع_أنواع_قسّم_سبيك_إلى_شارد_أنواع` | `spmd_types.types.partition_spec_to_shard_types` | دالة |
| `سبمد_أنواع_أنواع_قسّم_سبيك_اكسيس_ويث_قسّم_سبيك` | `spmd_types.types.PartitionSpec.axes_with_partition_spec` | دالة |
| `سبمد_أنواع_أنواع_قسّم_سبيك_جلب_شارد` | `spmd_types.types.partition_spec_get_shard` | دالة |
| `سبمد_أنواع_أنواع_نورماليز_اكسيس` | `spmd_types.types.normalize_axis` | دالة |
| `سبمد_أنواع_أنواع_نورماليز_ديم_شاردينج` | `spmd_types.types.normalize_dim_sharding` | دالة |
| `سبمد_أنواع_أنواع_نورماليز_قسّم_سبيك` | `spmd_types.types.normalize_partition_spec` | دالة |
| `سبمد_أنواع_أنواع_نورماليز_لوكال_نوع` | `spmd_types.types.normalize_local_type` | دالة |
| `سبمد_أنواع_أنواع_نورماليز_ميش` | `spmd_types.types.normalize_mesh` | دالة |
| `سبمد_أنواع_روليتشيك_رول_تشيك_خطأ` | `spmd_types.rulecheck.RuleCheckError` | دالة |
| `سبمد_أنواع_روليتشيك_رول_تشيك_ريبورت` | `spmd_types.rulecheck.RuleCheckReport` | دالة |
| `سبمد_أنواع_روليتشيك_رول_تشيك_ريجيكتيون` | `spmd_types.rulecheck.RuleCheckRejection` | دالة |
| `سبمد_أنواع_روليتشيك_روليتشيك` | `spmd_types.rulecheck.rulecheck` | دالة |
| `سبمد_أنواع_روليس_اوتبوت` | `spmd_types.rules.output` | دالة |
| `سبمد_أنواع_روليس_بيند_فوروارد_ارجس` | `spmd_types.rules.bind_forward_args` | دالة |
| `سبمد_أنواع_روليس_ريدوك_سكاتير` | `spmd_types.rules.reduce_scatter` | دالة |
| `سبمد_أنواع_روليس_رينتيربريت` | `spmd_types.rules.reinterpret` | دالة |
| `سبمد_أنواع_روليس_شغّل_تيبيتشيك` | `spmd_types.rules.run_typecheck` | دالة |
| `سبمد_أنواع_روليس_كل_إلى_كل` | `spmd_types.rules.all_to_all` | دالة |
| `سبمد_أنواع_روليس_كل_جاثير` | `spmd_types.rules.all_gather` | دالة |
| `سبمد_أنواع_روليس_كل_ريدوك` | `spmd_types.rules.all_reduce` | دالة |
| `سبمد_أنواع_روليس_كونفيرت` | `spmd_types.rules.convert` | دالة |
| `سبمد_أنواع_روليس_نديم_ويث_سبمد_نوع` | `spmd_types.rules.NdimWithSpmdType` | دالة |
| `سبمد_أنواع_روليس_هوك_شاب` | `spmd_types.rules.hook_shape` | دالة |
| `سبمد_أنواع_روليس_هوك_كوارجس` | `spmd_types.rules.hook_kwargs` | دالة |
| `سبمد_أنواع_روليس_يجنور` | `spmd_types.rules.ignore` | دالة |
| `سبمد_أنواع_روليس_ينسوم` | `spmd_types.rules.einsum` | دالة |
| `سبمد_أنواع_رونتيم_اسيرت_لوكال_نوع` | `spmd_types.runtime.assert_local_type` | دالة |
| `سبمد_أنواع_رونتيم_اسيرت_لوكال_نوع_ليك` | `spmd_types.runtime.assert_local_type_like` | دالة |
| `سبمد_أنواع_رونتيم_اسيرت_نوع` | `spmd_types.runtime.assert_type` | دالة |
| `سبمد_أنواع_رونتيم_اسيرت_نوع_ليك` | `spmd_types.runtime.assert_type_like` | دالة |
| `سبمد_أنواع_رونتيم_تراك` | `spmd_types.runtime.trace` | دالة |
| `سبمد_أنواع_رونتيم_جلب_قسّم_سبيك` | `spmd_types.runtime.get_partition_spec` | دالة |
| `سبمد_أنواع_رونتيم_ريجيستير_اوتوجراد_فونكتيون` | `spmd_types.runtime.register_autograd_function` | دالة |
| `سبمد_أنواع_رونتيم_ريجيستير_ديكومبوسيتيون` | `spmd_types.runtime.register_decomposition` | دالة |
| `سبمد_أنواع_رونتيم_ريجيستير_نو_تيبيتشيك` | `spmd_types.runtime.register_no_typecheck` | دالة |
| `سبمد_أنواع_رونتيم_رينتيربريت_نو_جراد` | `spmd_types.runtime.reinterpret_no_grad` | دالة |
| `سبمد_أنواع_رونتيم_لوكال` | `spmd_types.runtime.local` | دالة |
| `سبمد_أنواع_رونتيم_لوكال_طبّق` | `spmd_types.runtime.local_map` | دالة |
| `سبمد_أنواع_رونتيم_موتات_نوع` | `spmd_types.runtime.mutate_type` | دالة |
| `سبمد_أنواع_رونتيم_ميرج_أنواع` | `spmd_types.runtime.merge_types` | دالة |
| `سبمد_أنواع_رونتيم_نو_تيبيتشيك` | `spmd_types.runtime.no_typecheck` | دالة |
| `سبمد_أنواع_رونتيم_يملك_لوكال_نوع` | `spmd_types.runtime.has_local_type` | دالة |
| `سبمد_أنواع_أنواع_TYPE_تشيكينج` | `spmd_types.types.TYPE_CHECKING` | ثابت |
