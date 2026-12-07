      - name: Build APK
        run: |
          buildozer android debug || true
          SDKMANAGER="/home/runner/.buildozer/android/platform/android-sdk/cmdline-tools/latest/bin/sdkmanager"
          SDK_ROOT="/home/runner/.buildozer/android/platform/android-sdk"
          if [ -x "$SDKMANAGER" ]; then
            yes | "$SDKMANAGER" --sdk_root="$SDK_ROOT" "platforms;android-33" "build-tools;33.0.2" || true
          fi
          mkdir -p "$SDK_ROOT/build-tools"
          if [ -d "$SDK_ROOT/build-tools/33.0.2" ] && [ ! -e "$SDK_ROOT/build-tools/30.0.3" ]; then
            ln -s "$SDK_ROOT/build-tools/33.0.2" "$SDK_ROOT/build-tools/30.0.3"
          fi
          buildozer android debug
