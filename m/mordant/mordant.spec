%define _unpackaged_files_terminate_build 1

Name: mordant
Version: 3.1.1
Release: alt2

Summary: Multiplatform styled text and terminal interaction library for Kotlin
License: Apache-2.0
Group: Development/Java
URL: https://github.com/ajalt/mordant
VCS: https://github.com/ajalt/mordant

Source0: %name-%version.tar
Patch0: %name-%version-alt.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: xgradle
BuildRequires: java-21-openjdk-devel
BuildRequires: kotlin-gradle-plugin
BuildRequires: gradle-maven-publish-plugin
BuildRequires: mvn(com.github.ajalt.colormath:colormath)
BuildRequires: mvn(com.github.ajalt.colormath:colormath-jvm)
BuildRequires: mvn(net.java.dev.jna:jna)
BuildRequires: mvn(org.jetbrains:markdown-jvm)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-test-junit)

BuildArch: noarch

%description
Mordant is a Kotlin multiplatform library for colored terminal output,
terminal capability detection, interactive input and terminal widgets.
The JVM artifacts use the JNA backend for terminal access.

%package core
Summary: Mordant core terminal and styling library
Group: Development/Java

%description core
Core Kotlin and JVM publications of the Mordant terminal library.

%package jvm-jna
Summary: Mordant JNA terminal backend
Group: Development/Java

%description jvm-jna
JNA terminal backend for Mordant on the JVM.

%prep
%setup -q
%autopatch -p1
rm -rf buildSrc

# A 32-bit JVM cannot represent the upstream 4 GiB heap.
if [ "$(getconf LONG_BIT)" = 32 ]; then
    sed -i '/^\(org\.gradle\.jvmargs\|kotlin\.daemon\.jvmargs\)=/s/-Xmx4g/-Xmx1g/' \
        gradle.properties
fi
%mvn_package com.github.ajalt.mordant:mordant %name
%mvn_package com.github.ajalt.mordant:mordant-jvm %name
%mvn_package com.github.ajalt.mordant:mordant-core core
%mvn_package com.github.ajalt.mordant:mordant-core-jvm core
%mvn_package com.github.ajalt.mordant:mordant-jvm-jna* jvm-jna
%mvn_package :::sources: __noinstall

%build
%gradle_publish -PaltLinuxJvmOnly

%install
%gradle_register \
    --artifacts=mordant-core,mordant-core-jvm,mordant-jvm-jna,mordant,mordant-jvm
%gradle_install

%check
# Run the Kotlin/JUnit Markdown suite. The core suite requires Kotest.
%gradle_check -PaltLinuxJvmOnly -x :mordant:jvmTest :mordant-markdown:jvmTest

report=mordant-markdown/build/test-results/jvmTest/TEST-com.github.ajalt.mordant.markdown.MarkdownTest.xml
test -s "$report"
grep '^<testsuite ' "$report"

%files -f .mfiles-%name
%doc LICENSE.txt

%files core -f .mfiles-core
%files jvm-jna -f .mfiles-jvm-jna

%changelog
* Tue Dec 08 2026 Ivan Khanas <xeno@altlinux.org> 3.1.1-alt2
- Fix FTBFS: share the Kotlin Gradle plugin across modules.

* Sun Nov 29 2026 Ivan Khanas <xeno@altlinux.org> 3.1.1-alt1
- Initial build for ALT Linux.
