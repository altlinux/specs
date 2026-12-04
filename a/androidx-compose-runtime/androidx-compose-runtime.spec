%define _unpackaged_files_terminate_build 1

Name: androidx-compose-runtime
Version: 1.12.1
Release: alt1

Summary: AndroidX Compose runtime for desktop JVM applications
License: Apache-2.0
Group: Development/Java
URL: https://developer.android.com/jetpack/androidx/releases/compose-runtime
VCS: https://android.googlesource.com/platform/frameworks/support
BuildArch: noarch

Source0: %name-%version.tar
Source1: LICENSE.txt
Patch0: 0001-Publish-the-desktop-runtime.patch
Patch1: 0002-Preserve-the-desktop-release-JVM-ABI.patch
Patch2: 0003-Keep-the-Java-11-target.patch
Patch3: 0004-Use-Kotlin-2.2-for-the-desktop-runtime.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: rpm-build-java
BuildRequires: xgradle
BuildRequires: java-17-openjdk-devel
BuildRequires: kotlin-compiler
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-gradle-plugin)
BuildRequires: mvn(org.jetbrains.kotlin:compose-compiler-gradle-plugin)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm)
BuildRequires: mvn(androidx.compose.runtime:runtime-annotation-jvm)
BuildRequires: mvn(androidx.collection:collection-jvm)
BuildRequires: mvn(androidx.annotation:annotation-jvm)

%description
AndroidX Compose runtime implements composition, state observation and
snapshots for JVM desktop applications. Its original Kotlin module name is
required by code compiled against the Google desktop release.

%prep
%setup
%autopatch -p1
cp -p %SOURCE1 .
if [ "$(getconf LONG_BIT)" = 32 ]; then
    echo 'org.gradle.jvmargs=-Xmx768m' >> gradle.properties
    echo 'org.gradle.workers.max=1' >> gradle.properties
fi

%build
%gradle_publish

%install
%gradle_register --artifacts=runtime-desktop-
%gradle_install

%files -f .mfiles
%doc LICENSE.txt

%changelog
* Mon Nov 30 2026 Ivan Khanas <xeno@altlinux.org> 1.12.1-alt1
- Initial build for ALT.
