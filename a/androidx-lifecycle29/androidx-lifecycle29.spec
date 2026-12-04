%define _unpackaged_files_terminate_build 1

Name: androidx-lifecycle29
Version: 2.9.4
Release: alt1

Summary: AndroidX Lifecycle 2.9 compatibility APIs for desktop JVM applications
License: Apache-2.0
Group: Development/Java
URL: https://developer.android.com/jetpack/androidx/releases/lifecycle
VCS: https://android.googlesource.com/platform/frameworks/support
BuildArch: noarch

Source0: %name-%version.tar
Source1: LICENSE.txt
Patch0: 0001-Build-the-desktop-Lifecycle-modules.patch
Patch1: 0002-Keep-the-intermediate-JVM-source-set.patch
Patch2: 0003-Use-Kotlin-2.2-for-the-desktop-modules.patch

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
BuildRequires: mvn(androidx.compose.runtime:runtime-desktop)
BuildRequires: mvn(org.jspecify:jspecify)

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
%mvn_compat_version androidx.lifecycle:lifecycle-common-jvm %version
%mvn_compat_version androidx.lifecycle:lifecycle-runtime-desktop %version
%mvn_compat_version androidx.lifecycle:lifecycle-runtime-compose-desktop %version
%gradle_register --artifacts=lifecycle-common-jvm-,lifecycle-runtime-desktop-,lifecycle-runtime-compose-desktop-
%gradle_install

%files -f .mfiles
%doc LICENSE.txt

%changelog
* Mon Nov 30 2026 Ivan Khanas <xeno@altlinux.org> 2.9.4-alt1
- Initial build for ALT.
