%define _unpackaged_files_terminate_build 1

Name: androidx-graphics-shapes
Version: 1.1.0
Release: alt1

Summary: Rounded polygon shapes and morphing for the JVM
License: Apache-2.0
Group: Development/Java
URL: https://developer.android.com/jetpack/androidx/releases/graphics
VCS: https://android.googlesource.com/platform/frameworks/support
BuildArch: noarch

Source: %name-%version.tar
Patch0: 0001-Build-the-desktop-publication.patch
Patch1: 0002-Use-Kotlin-test-assertions.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: rpm-build-java
BuildRequires: xgradle
BuildRequires: java-17-openjdk-devel
BuildRequires: kotlin-compiler
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-gradle-plugin)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-test)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-test-junit)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(androidx.annotation:annotation-jvm)
BuildRequires: mvn(androidx.collection:collection-jvm)

%description
AndroidX Graphics Shapes constructs rounded polygons and interpolates
between them. This package provides the desktop JVM library.

%prep
%setup
%autopatch -p1

%build
%gradle_publish -PreleaseVersion=%version

%install
%gradle_register --artifacts=graphics-shapes-desktop-
%gradle_install

%check
%gradle_check -PreleaseVersion=%version

%files -f .mfiles
%doc LICENSE.txt

%changelog
* Fri Dec 18 2026 Ivan Khanas <xeno@altlinux.org> 1.1.0-alt1
- Initial build for ALT.
