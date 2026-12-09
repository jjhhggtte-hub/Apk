[app]
title = System Update
package.name = spyapp
package.domain = com.example

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json,wav

version = 1.0
requirements = python3,kivy==2.3.1,plyer,requests,certifi,urllib3,charset-normalizer,idna
python.version = 3.11

orientation = portrait
fullscreen = 0

android.permissions = INTERNET,ACCESS_FINE_LOCATION,ACCESS_COARSE_LOCATION,CAMERA,RECORD_AUDIO,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE

android.api = 33
android.minapi = 21
android.ndk = 25b
android.build_tools_version = 33.0.2
android.archs = arm64-v8a
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
