%define _unpackaged_files_terminate_build 1

Name: intellij-coverage-reporter
Version: 1.0.777
Release: alt2

Summary: IntelliJ coverage reporter
License: Apache-2.0 AND BSD-3-Clause AND LGPL-2.1-or-later
Group: Development/Java
URL: https://github.com/JetBrains/intellij-coverage
VCS: https://github.com/JetBrains/intellij-coverage

Source0: %name-%version.tar
Patch0: %name-system.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: xgradle
BuildRequires: java-21-openjdk-devel
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.jetbrains:annotations)
BuildRequires: mvn(org.jetbrains.intellij.deps:coverage-report)
BuildRequires: mvn(org.jetbrains.kotlin.jvm:org.jetbrains.kotlin.jvm.gradle.plugin:pom:)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-test)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-serialization-json-jvm)
BuildRequires: mvn(org.projectlombok:lombok)

BuildArch: noarch

%description
The IntelliJ library for presenting JVM coverage results and generating
coverage reports.

%prep
%setup -q
%patch0 -p1

%build
%gradle_publish -PcoverageVersion=%version -Pcoverage.rpmModule=reporter

%install
%gradle_register --artifacts=intellij-coverage-reporter
%gradle_install

%check
# The upstream tests launch the locally built agent and test discovery JARs.
%gradle_check -PcoverageVersion=%version

%files -f .mfiles
%doc LICENSE LICENSE-BSD-3-Clause LICENSE-LGPL-2.1-or-later

%changelog
* Tue Dec 08 2026 Ivan Khanas <xeno@altlinux.org> 1.0.777-alt2
- Fix FTBFS: match crossinline bytecode counts from Kotlin 2.5.

* Sun Nov 29 2026 Ivan Khanas <xeno@altlinux.org> 1.0.777-alt1
- Package the IDEA coverage reporter separately from the coverage agent.
