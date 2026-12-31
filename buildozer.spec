[app]

# (str) Title of your application
title = EcoTrack

# (str) Package name
package.name = ecotrack

# (str) Package domain (needed for android packaging)
package.domain = org.hackyoursummer

# (str) Source code directory where main.py lives
source.dir = .

# (list) Source files to include (let empty to include all files)
source.include_exts = py,png,jpg,kv,atlas

# (str) Application versioning
version = 0.1

# (list) Application requirements
# CRITICAL: Include all the Python external modules your app imports!
requirements = python3,kivy,kivymd,requests,urllib3,chardet,idna,certifi

# (str) Supported orientations (landscape, portrait or all)
orientation = portrait

# (bool) Indicate if the application should be fullscreen or not
fullscreen = 0

# ==============================================================================
# Android Specific Configurations
# ==============================================================================

# (list) Permissions required by your app
# CRITICAL: Your app requests data from an external backend API via HTTP/HTTPS
android.permissions = INTERNET

# (int) Target Android API, should be as high as possible.
android.api = 33

# (int) Minimum API your app will support
android.minapi = 21

# (str) Android NDK version to use (Buildozer usually auto-downloads the best match)
# android.ndk = 25b

# (bool) If true, then skip try to update the android sdk things
# android.skip_update = False

# (bool) Copy library instead of making a symbolic link
# android.copy_libs = 1

# (str) The Android architectural targets to build for
android.archs = arm64-v8a, armeabi-v7a

# (list) The Android styles/themes to use
android.allow_backup = True

[buildozer]

# (int) Log level (0 = error only, 1 = info, 2 = debug and outputs everything)
log_level = 2

# (int) Display warning if buildozer is run as root
warn_on_root = 1
