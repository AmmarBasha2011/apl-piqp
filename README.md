Last updated: 2026-12-05

# مكتبة piqp للغة APL

مكتبة piqp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `piqp`.

## التثبيت

```
عمار مكتبة تحميل piqp
```

أو من داخل مشروعك:

```apl
استورد piqp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `piqp`، فلازم تكون متسطبة:

```
pip install piqp
```

## الكلمات اللي بتضيفها

**40 عنصراً عربياً** (الدوال: 40، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيقب_بيقب_بيثون_JVP_نتيجة` | `piqp.piqp_python.JVPResult` | دالة |
| `بيقب_بيقب_بيثون_KKT_سولفير` | `piqp.piqp_python.KKTSolver` | دالة |
| `بيقب_بيقب_بيثون_افكس_2_JVP_نتيجة` | `piqp.piqp_python_avx2.JVPResult` | دالة |
| `بيقب_بيقب_بيثون_افكس_2_KKT_سولفير` | `piqp.piqp_python_avx2.KKTSolver` | دالة |
| `بيقب_بيقب_بيثون_افكس_2_دينس_VJP_نتيجة` | `piqp.piqp_python_avx2.DenseVJPResult` | دالة |
| `بيقب_بيقب_بيثون_افكس_2_دينس_سولفير` | `piqp.piqp_python_avx2.DenseSolver` | دالة |
| `بيقب_بيقب_بيثون_افكس_2_دينس_سولفير_جفب` | `piqp.piqp_python_avx2.DenseSolver.jvp` | دالة |
| `بيقب_بيقب_بيثون_افكس_2_دينس_سولفير_حدّث` | `piqp.piqp_python_avx2.DenseSolver.update` | دالة |
| `بيقب_بيقب_بيثون_افكس_2_دينس_سولفير_سولف` | `piqp.piqp_python_avx2.DenseSolver.solve` | دالة |
| `بيقب_بيقب_بيثون_افكس_2_دينس_سولفير_سيتوب` | `piqp.piqp_python_avx2.DenseSolver.setup` | دالة |
| `بيقب_بيقب_بيثون_افكس_2_دينس_سولفير_فجب` | `piqp.piqp_python_avx2.DenseSolver.vjp` | دالة |
| `بيقب_بيقب_بيثون_افكس_2_سبارس_VJP_نتيجة` | `piqp.piqp_python_avx2.SparseVJPResult` | دالة |
| `بيقب_بيقب_بيثون_افكس_2_سبارس_سولفير` | `piqp.piqp_python_avx2.SparseSolver` | دالة |
| `بيقب_بيقب_بيثون_افكس_2_سبارس_سولفير_جفب` | `piqp.piqp_python_avx2.SparseSolver.jvp` | دالة |
| `بيقب_بيقب_بيثون_افكس_2_سبارس_سولفير_حدّث` | `piqp.piqp_python_avx2.SparseSolver.update` | دالة |
| `بيقب_بيقب_بيثون_افكس_2_سبارس_سولفير_سولف` | `piqp.piqp_python_avx2.SparseSolver.solve` | دالة |
| `بيقب_بيقب_بيثون_افكس_2_سبارس_سولفير_سيتوب` | `piqp.piqp_python_avx2.SparseSolver.setup` | دالة |
| `بيقب_بيقب_بيثون_افكس_2_سبارس_سولفير_فجب` | `piqp.piqp_python_avx2.SparseSolver.vjp` | دالة |
| `بيقب_بيقب_بيثون_افكس_2_ستاتوس` | `piqp.piqp_python_avx2.Status` | دالة |
| `بيقب_بيقب_بيثون_افكس_2_سيتينجس` | `piqp.piqp_python_avx2.Settings` | دالة |
| `بيقب_بيقب_بيثون_افكس_2_معلومات` | `piqp.piqp_python_avx2.Info` | دالة |
| `بيقب_بيقب_بيثون_افكس_2_نتيجة` | `piqp.piqp_python_avx2.Result` | دالة |
| `بيقب_بيقب_بيثون_دينس_VJP_نتيجة` | `piqp.piqp_python.DenseVJPResult` | دالة |
| `بيقب_بيقب_بيثون_دينس_سولفير` | `piqp.piqp_python.DenseSolver` | دالة |
| `بيقب_بيقب_بيثون_دينس_سولفير_جفب` | `piqp.piqp_python.DenseSolver.jvp` | دالة |
| `بيقب_بيقب_بيثون_دينس_سولفير_حدّث` | `piqp.piqp_python.DenseSolver.update` | دالة |
| `بيقب_بيقب_بيثون_دينس_سولفير_سولف` | `piqp.piqp_python.DenseSolver.solve` | دالة |
| `بيقب_بيقب_بيثون_دينس_سولفير_سيتوب` | `piqp.piqp_python.DenseSolver.setup` | دالة |
| `بيقب_بيقب_بيثون_دينس_سولفير_فجب` | `piqp.piqp_python.DenseSolver.vjp` | دالة |
| `بيقب_بيقب_بيثون_سبارس_VJP_نتيجة` | `piqp.piqp_python.SparseVJPResult` | دالة |
| `بيقب_بيقب_بيثون_سبارس_سولفير` | `piqp.piqp_python.SparseSolver` | دالة |
| `بيقب_بيقب_بيثون_سبارس_سولفير_جفب` | `piqp.piqp_python.SparseSolver.jvp` | دالة |
| `بيقب_بيقب_بيثون_سبارس_سولفير_حدّث` | `piqp.piqp_python.SparseSolver.update` | دالة |
| `بيقب_بيقب_بيثون_سبارس_سولفير_سولف` | `piqp.piqp_python.SparseSolver.solve` | دالة |
| `بيقب_بيقب_بيثون_سبارس_سولفير_سيتوب` | `piqp.piqp_python.SparseSolver.setup` | دالة |
| `بيقب_بيقب_بيثون_سبارس_سولفير_فجب` | `piqp.piqp_python.SparseSolver.vjp` | دالة |
| `بيقب_بيقب_بيثون_ستاتوس` | `piqp.piqp_python.Status` | دالة |
| `بيقب_بيقب_بيثون_سيتينجس` | `piqp.piqp_python.Settings` | دالة |
| `بيقب_بيقب_بيثون_معلومات` | `piqp.piqp_python.Info` | دالة |
| `بيقب_بيقب_بيثون_نتيجة` | `piqp.piqp_python.Result` | دالة |
