%define _unpackaged_files_terminate_build 1

Name: poko
Version: 0.23.2
Release: alt2

Summary: Kotlin compiler plugin for plain Kotlin objects
License: Apache-2.0
Group: Development/Java
URL: https://github.com/drewhamilton/Poko
VCS: https://github.com/drewhamilton/Poko.git

BuildArch: noarch

Source0: %name-%version.tar
Patch0: %name-system.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: xgradle
BuildRequires: java-21-openjdk-devel
BuildRequires: kotlin-gradle-plugin
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-compiler-embeddable)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-test-junit)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(dev.zacsweers.kctfork:core)
BuildRequires: mvn(com.willowtreeapps.assertk:assertk-jvm)
BuildRequires: mvn(com.google.testparameterinjector:test-parameter-injector)

%description
Poko generates equals, hashCode and toString for plain Kotlin objects.
This package contains the annotations for Kotlin JVM projects.

%package compiler-plugin
Summary: Poko Kotlin compiler plugin
Group: Development/Java

%description compiler-plugin
Kotlin FIR and IR compiler extensions that implement Poko.

%package gradle-plugin
Summary: Gradle integration for the Poko Kotlin compiler plugin
Group: Development/Java

%description gradle-plugin
Gradle support for applying and configuring the Poko compiler plugin.

%prep
%setup -q
%autopatch -p1
%mvn_package dev.drewhamilton.poko:poko-annotations %name
%mvn_package dev.drewhamilton.poko:poko-annotations-jvm %name
%mvn_package dev.drewhamilton.poko:poko-compiler-plugin compiler-plugin
%mvn_package dev.drewhamilton.poko:poko-gradle-plugin gradle-plugin
%mvn_package dev.drewhamilton.poko:dev.drewhamilton.poko.gradle.plugin \
    gradle-plugin
%mvn_package :::sources: __noinstall

%build
%gradle_publish

%install
%gradle_register \
    --artifacts=poko-annotations,poko-compiler-plugin,poko-gradle-plugin
%mvn_artifact \
    "$HOME/.m2/repository/dev/drewhamilton/poko/dev.drewhamilton.poko.gradle.plugin/%version/dev.drewhamilton.poko.gradle.plugin-%version.pom"
%gradle_install

%check
# TestKit fixtures resolve external Gradle versions and repositories offline.
# Compile those fixtures and run the upstream compiler and JVM behavior tests.
%gradle_check -x :poko-gradle-plugin:test :poko-gradle-plugin:testClasses
find poko-compiler-plugin/build/test-results/test poko-tests/build/test-results/jvmTest \
    -name 'TEST-*.xml' -exec grep '^<testsuite ' {} +

%files -f .mfiles-%name
%doc LICENSE

%files compiler-plugin -f .mfiles-compiler-plugin

%files gradle-plugin -f .mfiles-gradle-plugin

%changelog
* Tue Dec 08 2026 Ivan Khanas <xeno@altlinux.org> 0.23.2-alt2
- Fix FTBFS: import the Kotlin 2.5 FIR type parameter extension.

* Wed Nov 25 2026 Ivan Khanas <xeno@altlinux.org> 0.23.2-alt1
- Initial build for ALT.
