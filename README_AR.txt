بناء APK للعبة DRIFT X8
========================
المشروع جاهز (main.py + buildozer.spec + GitHub Actions).

الطريقة 1 - أسهل واحدة (من غير ما تثبّت حاجة): GitHub
  1) اعمل حساب على github.com وأنشئ Repository جديد.
  2) ارفع كل محتويات الفولدر ده (بما فيهم فولدر .github).
  3) افتح تبويب Actions > "Build APK" > Run workflow.
  4) استنى حوالي 20-40 دقيقة، وبعدها نزّل الـ APK من Artifacts (DRIFT-X8-apk).
  5) انقله للموبايل وثبّته (فعّل "التثبيت من مصادر غير معروفة").

الطريقة 2 - على لينكس / WSL / Colab:
  pip install buildozer cython
  buildozer android debug
  الملف هيطلع في فولدر bin/

تعديلات اتعملت على الكود للأندرويد:
  - حفظ التقدم والصوت في مجلد التطبيق الخاص (ANDROID_PRIVATE)
  - مسارات خطوط عربية احتياطية من نظام الأندرويد
