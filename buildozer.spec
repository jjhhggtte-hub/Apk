[app]
title = System Update
package.name = spyapp
package.domain = com.example.spyapp
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json,wav
version = 1.0
requirements = python3,kivy,plyer,requests,certifi,urllib3,idna
python.version = 3.11
orientation = portrait
fullscreen = 0

# الأذونات المطلوبة للتجسس
android.permissions = INTERNET,ACCESS_FINE_LOCATION,ACCESS_COARSE_LOCATION,CAMERA,RECORD_AUDIO,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE

# توافق النسخ (مهم جدًا لتجنب خطأ البناء)
android.api = 33
android.minapi = 21
android.ndk = 25b
android.build_tools_version = 33.0.2
android.archs = arm64-v8a
android.accept_sdk_license = True

# إعدادات Bootstrap
p4a.bootstrap = sdl2
p4a.dist_name = spyapp

# إعدادات Gradle للتوافق
p4a.build_gradle_compile_sdk_version = 33
p4a.build_gradle_build_tools_version = 33.0.2
p4a.build_gradle_target_sdk_version = 33
p4a.build_gradle_min_sdk_version = 21

# وصفة البناء (تسريع وتجنب إعادة التجميع)
p4a.recipe = python3,sdl2,pyjnius,android,kivy,plyer,requests,certifi,urllib3,idna,sqlite3,openssl,libffi

# === إعدادات الإخفاء (الأهم) ===
p4a.android_entrypoint = org.kivy.android.PythonActivity
p4a.android_apptheme = @android:style/Theme.NoTitleBar
p4a.window_flags = notouchable,notask,alwaysfocusable,notopmost

[buildozer]
log_level = 2
warn_on_root = 1
