%define _unpackaged_files_terminate_build 1

Name: androidx-savedstate
Version: 1.4.0
Release: alt2

Summary: AndroidX SavedState and its Compose integration for desktop JVMs
License: Apache-2.0
Group: Development/Java
URL: https://developer.android.com/jetpack/androidx/releases/savedstate
VCS: https://android.googlesource.com/platform/frameworks/support
BuildArch: noarch

Source0: %name-%version.tar
Source1: LICENSE.txt
Patch0: 0001-Build-the-SavedState-desktop-publications.patch
Patch1: 0002-Keep-the-original-Kotlin-metadata-version.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: rpm-build-java
BuildRequires: xgradle
BuildRequires: java-17-openjdk-devel
BuildRequires: kotlin-compiler
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-gradle-plugin)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-serialization)
BuildRequires: mvn(org.jetbrains.kotlin:compose-compiler-gradle-plugin)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-serialization-core-jvm)
BuildRequires: mvn(androidx.annotation:annotation-jvm)
BuildRequires: mvn(androidx.lifecycle:lifecycle-common-jvm)
BuildRequires: mvn(androidx.compose.runtime:runtime-desktop)

%description
Google AndroidX SavedState stores state across recreation of desktop JVM
components and integrates with Compose.

%prep
%setup
%autopatch -p1
cp -p %SOURCE1 .

%build
%gradle_publish

%install
%gradle_register --artifacts=savedstate-desktop-,savedstate-compose-desktop-
%gradle_install

%files -f .mfiles
%doc LICENSE.txt

%changelog
* Thu Dec 17 2026 Ivan Khanas <xeno@altlinux.org> 1.4.0-alt2
- Build with AndroidX Lifecycle 2.11.

* Tue Dec 01 2026 Ivan Khanas <xeno@altlinux.org> 1.4.0-alt1
- Initial build for ALT.
