[app]

# عنوان التطبيق
title = System Update

# اسم الحزمة
package.name = spyapp
package.domain = com.example

# دليل المصدر
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json,wav

# الإصدار
version = 1.0

# المكتبات المطلوبة (مبسطة لتسريع البناء)
requirements = python3,kivy,plyer,requests,certifi,urllib3,idna

# إصدار بايثون
python.version = 3.11

# اتجاه الشاشة
orientation = portrait
fullscreen = 0

# الأذونات
android.permissions = INTERNET,ACCESS_FINE_LOCATION,ACCESS_COARSE_LOCATION,CAMERA,RECORD_AUDIO,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE

# إعدادات أندرويد
android.api = 33
android.minapi = 21
android.ndk = 25b
android.build_tools_version = 33.0.2
android.archs = arm64-v8a
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
