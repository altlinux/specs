%define _unpackaged_files_terminate_build 1

Name: kotlin-logging
Version: 8.0.7
Release: alt2

Summary: Lightweight multiplatform logging framework for Kotlin
License: Apache-2.0
Group: Development/Java
URL: https://github.com/oshai/kotlin-logging
VCS: https://github.com/oshai/kotlin-logging

Source0: %name-%version.tar
Patch0: 0001-Build-Kotlin-Logging-JVM-with-Sisyphus-dependencies.patch
Patch1: 0002-Use-a-language-level-supported-by-Kotlin-2.5.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: xgradle
BuildRequires: java-21-openjdk-devel
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-gradle-plugin)
BuildRequires: mvn(org.graalvm.sdk:nativeimage)
BuildRequires: mvn(org.slf4j:slf4j-api:2)
BuildRequires: mvn(ch.qos.logback:logback-classic)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-slf4j)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-test)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-test)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires: mvn(org.mockito:mockito-core)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-test-junit5)
BuildRequires: mvn(org.apache.logging.log4j:log4j-core)

BuildArch: noarch

%description
Kotlin Logging is a lightweight multiplatform logging framework and facade.
This package publishes the upstream JVM artifact io.github.oshai:kotlin-logging-jvm.

%prep
%setup
%autopatch -p1

%build
%gradle_publish

%install
%gradle_register --artifacts=kotlin-logging-jvm
%gradle_install

%check
# Test-only Logstash JSON, SLF4J 2 JUL, and Log4j-to-SLF4J 2 inputs are not
# available as compatible target RPMs; retain testCompile and all other JVM tests.
%gradle_check -PaltOfflineTestProviders

%files -f .mfiles
%doc LICENSE

%changelog
* Tue Dec 08 2026 Ivan Khanas <xeno@altlinux.org> 8.0.7-alt2
- Fix FTBFS: raise Kotlin language and API levels to 2.2.

* Fri Nov 27 2026 Ivan Khanas <xeno@altlinux.org> 8.0.7-alt1
- Initial build for ALT.
