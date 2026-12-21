# Ready-to-Use Contract & Invoice Protection Clauses (Arabic & English)

Use these clauses when `reality-anchor` audits software development contracts, system modification quotes, or freelance retainers exposed to exchange-rate (FX) volatility, delayed settlement, or infrastructure boundaries.

## 1. Purchasing-Power Indexing Clause (بند تثبيت القيمة الشرائية للدفعات)

### الصيغة العربية (للعقود المحلية)

> **بند معيار التقييم وسداد الدفعات المرحلية:**
> "اتفق الطرفان على أن القيمة الإجمالية للعقد مقومة بمعيار مرجعي يعادل **[المبلغ بالدولار أو المعيار المتفق عليه]** عند تاريخ التوقيع. وتُسدد كل دفعة مرحلية بالعملة المحلية وفق سعر الصرف الفعلي السائد في السوق الموازي/التجاري يوم التحويل الفعلي للدفعة إلى حساب المطور، وليس وفق سعر الصرف السائد يوم توقيع العقد. وفي حال تأخر سداد أي دفعة لأكثر من (5) أيام عمل عن موعد استحقاقها، يُعاد احتساب المبلغ الاسمي للدفعة تلقائياً بما يحفظ قيمتها الحقيقية الكاملة يوم السداد."

### English Version

> **Valuation Benchmark & Milestone Settlement Clause:**
> "Both parties agree that the total contract value is benchmarked at **[Amount in USD / Stable Reference Unit]** as of the Effective Date. Each milestone tranche may be settled in local currency calculated at the prevailing commercial exchange rate on the **actual date of funds transfer**, rather than the exchange rate on the contract signing date. Payments settled via peer-to-peer (P2P) or mobile banking bridges shall include a **2.5% conversion spread buffer**."

## 2. Exchange-Rate Corridor & Kill-Switch Clause (بند النطاق الآمن ومفتاح إيقاف الترخيص)

### الصيغة العربية

> **بند النطاق الآمن لسعر الصرف وترخيص التشغيل:**
> "في العقود المقومة بالعملة المحلية، يُسمح بتذبذب سعر الصرف ضمن نطاق أمان قدره (**±5%**) بين تاريخ إصدار الفاتورة وتاريخ السداد. إذا تجاوز التغير في سعر الصرف نسبة **5%** قبل إتمام التحويل، يتم تعديل المبلغ الاسمي للدفعة المتبقية بنفس النسبة تلقائياً. ويعمل النظام المسلم للعميل بترخيص تشغيل مرحلي (Staging License) يتجدد تلقائياً ويتحول إلى ترخيص دائم (Perpetual Production Key) فور إتمام تسوية الدفعة النهائية كاملة."

### English Version

> **FX Corridor & Production License Gate:**
> "Nominal local-currency invoices remain valid within a **+/- 5.0% exchange-rate corridor** for up to **7 calendar days** from issuance. If the exchange rate shifts by more than 5.0% prior to settlement, the nominal invoice amount shall be automatically indexed to the updated rate. Deployed software operates under a time-bounded staging license until final milestone settlement is verified, upon which the perpetual offline production key is issued."

## 3. Offline Environment & Hardware Scope Clause (بند حدود البيئة التشغيلية والعتاد)

### الصيغة العربية

> **بند استقلالية التشغيل المحلي والنسخ الاحتياطي:**
> "يلتزم المطور بتسليم النظام مهيأً للعمل المحلي المستقل (Offline-First) عند انقطاع خدمة الإنترنت، مع حفظ البيانات محلياً على جهاز العميل. ويلتزم العميل بتوفير وحدة تخزين خارجية أو قسم قرص مستقل (`D:\`) لمسار النسخ الاحتياطي التلقائي، ولا يتحمل المطور مسؤولية تلف نظام التشغيل أو القطع المادي للكهرباء خارج نطاق قاعدة البيانات المحلية المؤمنة."
