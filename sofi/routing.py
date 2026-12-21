ROUTES=[(("واجهة","frontend","react","تصميم","تجربة المستخدم","ui"),"frontend"),(("flutter","موبايل","mobile"),"mobile"),(("اختبار","qa","test","جودة"),"qa"),(("أمان","security","ثغرة"),"security"),(("نشر","سيرفر","devops","caddy","تشغيل"),"platform"),(("laravel","api","backend","خلفية","قاعدة بيانات"),"backend")]
def classify(text):
 value=text.casefold(); scored=[(sum(term in value for term in terms),dept) for terms,dept in ROUTES]; score,dept=max(scored,default=(0,"architect")); return dept if score else "architect"
