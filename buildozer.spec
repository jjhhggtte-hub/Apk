[app]

# (str) Title of your application
title = System Update

# (str) Package name
package.name = spyapp

# (str) Package domain (needed for android/ios packaging)
package.domain = com.example.spyapp

# (str) Source code where the main.py live
source.dir = .

# (list) Source files to include (let empty to include all the files)
source.include_exts = py,png,jpg,kv,atlas,json,wav

# (str) Application versioning (method 1)
version = 1.0

# (list) Application requirements
# (comma separated e.g. requirements = sqlite3,kivy)
requirements = python3,kivy,plyer,requests,certifi,urllib3,idna,openssl

# (str) Custom source folders for requirements
# sets custom source for any requirements with recipes
# requirements.source.kivy = ../../kivy

# (str) Python version to use
python.version = 3.11

# (str) Supported orientation (landscape, sensorLandscape, portrait or all)
orientation = portrait

# (bool) Indicate if the application should be fullscreen or not
fullscreen = 0

# (list) Permissions
android.permissions = INTERNET,ACCESS_FINE_LOCATION,ACCESS_COARSE_LOCATION,CAMERA,RECORD_AUDIO,WRITE_EXTERNAL_STORAGE

# (int) Target Android API, should be as high as possible.
android.api = 33

# (int) Minimum API your APK / AAB will support.
android.minapi = 21

# (int) Android SDK version to use
android.sdk = 250

# (str) Android NDK version to use
android.ndk_api = 21

# (str) Android build tools version to use
android.build_tools_version = 33.0.2

# (list) The Android archs to build for
android.archs = arm64-v8a,armeabi-v7a

# (bool) indicate whether the glass bar must be visible
android.accept_sdk_license = True

# (str) python-for-android branch to use, defaults to master
p4a.branch = master

# (str) p4a bootstrap to use
p4a.bootstrap = sdl2

# (str) The directory in which python-for-android should look for your own build recipes
p4a.dist_name = spyapp

# (str) python-for-android build_gradle_compile_sdk_version
p4a.build_gradle_compile_sdk_version = 33

# (str) python-for-android build_gradle_build_tools_version
p4a.build_gradle_build_tools_version = 33.0.2

# (str) python-for-android build_gradle_target_sdk_version
p4a.build_gradle_target_sdk_version = 33

# (str) python-for-android build_gradle_min_sdk_version
p4a.build_gradle_min_sdk_version = 21

# (str) p4a recipe override (disabled to avoid recipe conflicts)
# p4a.recipe = python3,sdl2,pyjnius,android,kivy,plyer,requests,certifi,urllib3,idna,sqlite3,openssl,libffi

# (str) python-for-android entrypoint
p4a.android_entrypoint = org.kivy.android.PythonActivity

# (str) Android app theme
p4a.android_apptheme = @android:style/Theme.NoTitleBar

# (list) Pattern to whitelist for the whole project
# android.whitelist =

# (list) Path to a custom whitelist file
# android.whitelist_src =

# (list) Pattern to blacklist for the whole project
# android.blacklist =

# (list) Path to a custom blacklist file
# android.blacklist_src =

# (list) List of Java .jar files to add to the libs so that they can be included in the android build
# android.add_jars = foo.jar,bar.jar,path/to/more/*.jar

# (list) List of Java files to add to the android build (can contain wildcards)
# android.add_src =

# (list) Android AAR archives to add
# android.add_aars =

# (list) Gradle dependencies to add
# android.gradle_dependencies =

# (list) Java classes to add to the android build, can be listed as comma separated
# android.add_java_files =

# (bool) Copy library instead of making a libpymodules.so
# android.copy_libs = 1

# (list) The Android archs to build for, choices: armeabi-v7a, arm64-v8a, x86, x86_64
# (str) osm bonus library to include
# android.presplash_color = #FFFFFF

[buildozer]

# (int) Log level (0 = error only, 1 = info, 2 = debug (with command output))
log_level = 2

# (int) Display warning if run as root
warn_on_root = 1

# (str) Path to build directory (optional)
# build_dir = ./.buildozer

# (str) Path to build output (optional)
# bin_dir = ./bin

# (bool) Indicate if you want the buildozer command to show warnings about istalled SDKs
android.screenshots = False
