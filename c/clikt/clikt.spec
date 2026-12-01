%define _unpackaged_files_terminate_build 1

Name: clikt
Version: 5.1.0
Release: alt1

Summary: Command line interface parsing for Kotlin
License: Apache-2.0
Group: Development/Java
URL: https://github.com/ajalt/clikt
VCS: https://github.com/ajalt/clikt

Source0: %name-%version.tar
Patch0: %name-%version-alt.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: xgradle
BuildRequires: java-21-openjdk-devel
BuildRequires: kotlin-gradle-plugin
BuildRequires: gradle-maven-publish-plugin
BuildRequires: mvn(com.github.ajalt.mordant:mordant-core-jvm)
BuildRequires: mvn(com.github.ajalt.mordant:mordant-jvm)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-test-junit)
BuildRequires: kotlinx-coroutines
BuildRequires: mvn(com.github.stefanbirkner:system-rules)
BuildRequires: mvn(com.google.jimfs:jimfs)

BuildArch: noarch

%description
Clikt is a Kotlin library for building command line interfaces. This
package provides its Mordant integration for styled terminal output
and interactive prompts on the JVM.

%package core
Summary: Core command line parsing library for Clikt
Group: Development/Java

%description core
Core JVM library for parsing arguments and options, managing subcommands,
and generating help and shell completion.

%prep
%setup -q
%autopatch -p1
%mvn_package com.github.ajalt.clikt:clikt-core* core
%mvn_package com.github.ajalt.clikt:clikt %name
%mvn_package com.github.ajalt.clikt:clikt-jvm %name
%mvn_package :::sources: __noinstall

%build
%gradle_publish

%install
%gradle_register --artifacts=clikt-core,clikt-core-jvm,clikt,clikt-jvm
%gradle_install

%check
%gradle_check :test:jvmTest
find test/build/test-results/jvmTest -name 'TEST-*.xml' -exec grep -h '^<testsuite ' {} + | tee clikt-test-results.txt
test -s clikt-test-results.txt

%files -f .mfiles-%name
%doc LICENSE.txt

%files core -f .mfiles-core
%changelog
* Sun Nov 29 2026 Ivan Khanas <xeno@altlinux.org> 5.1.0-alt1
- Initial build for ALT Linux.
