%define _unpackaged_files_terminate_build 1

Name: androidx-lifecycle
Version: 2.11.0
Release: alt1

Summary: AndroidX lifecycle APIs for desktop JVM applications
License: Apache-2.0
Group: Development/Java
URL: https://developer.android.com/jetpack/androidx/releases/lifecycle
VCS: https://android.googlesource.com/platform/frameworks/support
BuildArch: noarch

Source0: %name-%version.tar
Source1: LICENSE.txt
Patch0: 0001-Build-the-Google-desktop-Lifecycle-publications.patch
Patch1: 0002-Build-the-desktop-SavedState-and-Compose-ViewModel-publications.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: rpm-build-java
BuildRequires: xgradle
BuildRequires: java-17-openjdk-devel
BuildRequires: kotlin-compiler
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-gradle-plugin)
BuildRequires: mvn(org.jetbrains.kotlin:compose-compiler-gradle-plugin)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm)
BuildRequires: mvn(androidx.annotation:annotation-jvm)
BuildRequires: mvn(androidx.arch.core:core-common)
BuildRequires: mvn(androidx.collection:collection-jvm)
BuildRequires: mvn(androidx.compose.runtime:runtime-desktop)
BuildRequires: mvn(org.jspecify:jspecify)
BuildRequires: mvn(androidx.savedstate:savedstate-desktop)
BuildRequires: mvn(androidx.savedstate:savedstate-compose-desktop)
BuildRequires: mvn(org.jetbrains.compose.runtime:runtime-saveable-desktop)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-serialization-core-jvm)

%description
AndroidX Lifecycle provides lifecycle events, observers and their Compose
integration for desktop applications built with Kotlin or Java.

%prep
%setup
%autopatch -p1
cp -p %SOURCE1 .

%build
%gradle_publish

%install
%gradle_register --artifacts=lifecycle-common-jvm-,lifecycle-runtime-desktop-,lifecycle-runtime-compose-desktop-,lifecycle-viewmodel-desktop-,lifecycle-viewmodel-compose-desktop-,lifecycle-viewmodel-savedstate-desktop-
%gradle_install

%files -f .mfiles
%doc LICENSE.txt

%changelog
* Tue Dec 01 2026 Ivan Khanas <xeno@altlinux.org> 2.11.0-alt1
- Initial build for ALT.
