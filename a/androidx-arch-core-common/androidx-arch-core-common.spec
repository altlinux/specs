%define _unpackaged_files_terminate_build 1

Name: androidx-arch-core-common
Version: 2.2.0
Release: alt1

Summary: AndroidX architecture component utilities for the JVM
License: Apache-2.0
Group: Development/Java
URL: https://developer.android.com/jetpack/androidx/releases/arch-core
VCS: https://android.googlesource.com/platform/frameworks/support
BuildArch: noarch

Source0: %name-%version.tar
Source1: LICENSE.txt
Patch0: 0001-Publish-the-standalone-Java-library.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: /proc
BuildRequires: rpm-build-java
BuildRequires: xgradle
BuildRequires: java-17-openjdk-devel
BuildRequires: mvn(androidx.annotation:annotation)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.hamcrest:hamcrest)

%description
Core JVM utilities used by AndroidX architecture components, including ordered
maps that support removal while traversing their entries.

%prep
%setup
%autopatch -p1
cp -p %SOURCE1 .

%build
%gradle_publish

%install
%gradle_register
%gradle_install

%check
%gradle_check

%files -f .mfiles
%doc LICENSE.txt

%changelog
* Mon Nov 30 2026 Ivan Khanas <xeno@altlinux.org> 2.2.0-alt1
- Initial build of AndroidX architecture core-common for ALT.
