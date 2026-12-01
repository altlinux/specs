%define _unpackaged_files_terminate_build 1

Name: night-config
Version: 3.9.0
Release: alt1

Summary: Java core and TOML libraries for NightConfig
License: LGPL-3.0-or-later
Group: Development/Java
URL: https://github.com/TheElectronWill/night-config
VCS: https://github.com/TheElectronWill/night-config.git

BuildArch: noarch

Source0: %name-%version.tar
Source1: night-config-toml-test-d2f3945.tar.xz
Patch0: night-config-alt.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: xgradle
BuildRequires: maven-local
BuildRequires: java-1.8.0-openjdk-devel
BuildRequires: java-11-openjdk-devel
BuildRequires: java-17-openjdk-devel
BuildRequires: java-21-openjdk-devel
BuildRequires: gradle-mrjar-plugin
BuildRequires: gradle-kotlin-dsl-plugin
BuildRequires: mvn(org.jacoco:org.jacoco.agent)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)

%description
NightConfig configuration core and TOML parser for Java.

%prep
%setup -q
%patch0 -p1
%mvn_package :::sources: __noinstall
%mvn_package :::javadoc: __noinstall
mkdir -p test-multiple/src/test/resources/toml-test
tar -xJf %SOURCE1 -C test-multiple/src/test/resources/toml-test

%build
%gradle_publish

%install
%gradle_register --artifacts=core-,toml-
%gradle_install

%check
%gradle_check

%files -f .mfiles
%doc README.md LICENSE

%changelog
* Sat Nov 14 2026 Ivan Khanas <xeno@altlinux.org> 3.9.0-alt1
- Initial build for ALT.
