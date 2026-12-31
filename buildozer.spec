name: Build EcoTrack Android App

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]
  workflow_dispatch:

jobs:
  build:
    runs-on: ubuntu-22.04

    steps:
    - name: Checkout Code Repository
      uses: actions/checkout@v4

    - name: Set up Python Environment
      uses: actions/setup-python@v5
      with:
        python-version: '3.10'

    - name: Install System Build Dependencies
      run: |
        sudo apt update
        sudo apt install -y git zip unzip openjdk-17-jdk autoconf libtool pkg-config zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo5 cmake libffi-dev libssl-dev build-essential ccache

    - name: Install Buildozer & Dependencies
      run: |
        pip install --upgrade pip
        pip install buildozer "cython<3.0" setuptools virtualenv

    - name: Compile Android APK via Buildozer
      run: |
        yes | buildozer android debug
      env:
        BUILDOZER_WARN_ON_ROOT: 0

    - name: Archive Android Application Package Artifact
      uses: actions/upload-artifact@v4
      with:
        name: EcoTrack-Android-Debug-APK
        path: bin/*.apk
        retention-days: 7
