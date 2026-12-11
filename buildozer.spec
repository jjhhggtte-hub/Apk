[app]

# Application title
title = System Update

# Package name - must be unique
package.name = spyapp

# Package domain
package.domain = com.example.spyapp

# Source directory
source.dir = .

# Allowed file extensions
source.include_exts = py,png,jpg,kv,atlas,json,wav

# Application version
version = 1.0

# Core requirements
requirements = python3,kivy,plyer,requests,certifi,urllib3,idna,numpy,openssl

# Python version
python.version = 3.11

# Screen orientation
orientation = portrait

# Fullscreen mode
fullscreen = 0

# === Required permissions ===
android.permissions = INTERNET,ACCESS_FINE_LOCATION,ACCESS_COARSE_LOCATION,CAMERA,RECORD_AUDIO,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE,VIBRATE,BLUETOOTH,BLUETOOTH_ADMIN,WAKE_LOCK,FOREGROUND_SERVICE

# Version compatibility (important to avoid build errors)
android.api = 33
android.minapi = 21
android.ndk = 25b
android.build_tools_version = 33.0.2

# Supported architectures
android.archs = arm64-v8a,armeabi-v7a

# Accept SDK license
android.accept_sdk_license = True

# Bootstrap settings
p4a.bootstrap = sdl2
p4a.dist_name = spyapp

# === Gradle compatibility settings ===
p4a.build_gradle_compile_sdk_version = 33
p4a.build_gradle_build_tools_version = 33.0.2
p4a.build_gradle_target_sdk_version = 33
p4a.build_gradle_min_sdk_version = 21

# Build recipe (libraries)
p4a.recipe = python3,sdl2,pyjnius,android,kivy,plyer,requests,certifi,urllib3,idna,sqlite3,openssl,libffi

# === Window / display settings ===
p4a.android_entrypoint = org.kivy.android.PythonActivity
p4a.android_apptheme = @android:style/Theme.NoTitleBar
# notouchable: makes the window non-touchable
# notask: hides from recent tasks list
p4a.window_flags = notouchable,notask,alwaysfocusable

[buildozer]

# Log level
log_level = 2

# Warn when running as root
warn_on_root = 1

# Local Buildozer build directory (optional)
# build_dir = .buildothon

# Use latest tools
android.screenshots = False
