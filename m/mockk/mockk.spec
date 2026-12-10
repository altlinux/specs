%define _unpackaged_files_terminate_build 1

Name: mockk
Version: 1.14.12
Release: alt2

Summary: Kotlin mocking library for the JVM
License: Apache-2.0
Group: Development/Java
URL: https://mockk.io/
VCS: https://github.com/mockk/mockk.git
BuildArch: noarch

Source: %name-%version.tar
Patch0: 0001-Publish-the-MockK-JVM-variants-with-system-Gradle.patch
Patch1: 0002-Keep-the-legacy-Kotlin-default-method-fixture.patch
Patch2: 0003-Explicitly-type-the-reference-count-decrement-result.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: java-21-openjdk-devel
BuildRequires: xgradle
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(net.bytebuddy:byte-buddy)
BuildRequires: mvn(net.bytebuddy:byte-buddy-agent)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-reflect)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-test-junit5)
BuildRequires: mvn(org.jetbrains.kotlin.multiplatform:org.jetbrains.kotlin.multiplatform.gradle.plugin:pom:)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-bom:pom:)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-test-jvm)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(org.junit.platform:junit-platform-launcher)
BuildRequires: mvn(org.junit:junit-bom:pom:)
BuildRequires: mvn(org.objenesis:objenesis)

%description
MockK lets Kotlin tests create mocks, specify behavior and verify calls.
The package provides the JVM API and its publication metadata.

%package agent
Summary: Bytecode instrumentation for MockK
Group: Development/Java

%description agent
The MockK JVM agent uses Byte Buddy to instrument classes and objects.

%package agent-api
Summary: MockK instrumentation interfaces
Group: Development/Java

%description agent-api
Interfaces used by the MockK JVM agent and mocking engine.

%package core
Summary: Core utilities for MockK
Group: Development/Java

%description core
Core types and utilities shared by MockK modules.

%package dsl
Summary: Kotlin mocking DSL for MockK
Group: Development/Java

%description dsl
The definitions for stubbing and verifying mock calls in Kotlin.

%package bdd
Summary: Behavior-driven test API for MockK
Group: Development/Java

%description bdd
Given, when and then helpers for describing behavior in Kotlin tests.

%package context-parameters
Summary: Kotlin context parameter support for MockK
Group: Development/Java

%description context-parameters
MockK extensions for Kotlin functions that use context parameters.

%prep
%setup
%autopatch -p1

%build
JAVA_HOME=%_jvmdir/java-21-openjdk \
    %gradle_publish -Pversion=%version \
    -Pio_mockk_java_toolchain_main_version=21 \
    -Pio_mockk_java_toolchain_test_version=21 \
    -Pkotlin.compiler.execution.strategy=in-process

%install
%mvn_package :mockk-agent agent
%mvn_package :mockk-agent-jvm agent
%mvn_package :mockk-agent-api agent-api
%mvn_package :mockk-agent-api-jvm agent-api
%mvn_package :mockk-core core
%mvn_package :mockk-core-jvm core
%mvn_package :mockk-dsl dsl
%mvn_package :mockk-dsl-jvm dsl
%mvn_package :mockk-bdd bdd
%mvn_package :mockk-bdd-jvm bdd
%mvn_package :mockk-context-parameters context-parameters
%mvn_package :mockk-context-parameters-jvm context-parameters
%gradle_register --artifacts=mockk
%gradle_install

%check
JAVA_HOME=%_jvmdir/java-21-openjdk \
    %gradle_check -Pversion=%version \
    -Pio_mockk_java_toolchain_main_version=21 \
    -Pio_mockk_java_toolchain_test_version=21 \
    -Pkotlin.compiler.execution.strategy=in-process

%files -f .mfiles
%doc LICENSE

%files agent -f .mfiles-agent

%files agent-api -f .mfiles-agent-api

%files core -f .mfiles-core

%files dsl -f .mfiles-dsl

%files bdd -f .mfiles-bdd

%files context-parameters -f .mfiles-context-parameters

%changelog
* Tue Dec 08 2026 Ivan Khanas <xeno@altlinux.org> 1.14.12-alt2
- Fix FTBFS: declare the reference-count decrement return type for Kotlin 2.5.

* Tue Nov 24 2026 Ivan Khanas <xeno@altlinux.org> 1.14.12-alt1
- Initial build for ALT.
