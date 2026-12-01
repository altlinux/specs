%define _unpackaged_files_terminate_build 1

Name: intellij-coverage-agent
Version: 1.0.777
Release: alt1

Summary: IntelliJ IDEA JVM code coverage agent
License: Apache-2.0 AND BSD-3-Clause AND LGPL-2.1-or-later
Group: Development/Java
URL: https://github.com/JetBrains/intellij-coverage
VCS: https://github.com/JetBrains/intellij-coverage

Source0: %name-%version.tar
Patch0: intellij-coverage-agent-system.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: xgradle
BuildRequires: java-21-openjdk-devel
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.jetbrains:annotations)
BuildRequires: mvn(org.jetbrains.kotlin.jvm:org.jetbrains.kotlin.jvm.gradle.plugin:pom:)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-test)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-serialization-json-jvm)
BuildRequires: mvn(org.projectlombok:lombok)

BuildArch: noarch

%description
The IntelliJ IDEA JVM coverage agent, test discovery agent and offline
coverage runtime.

%package test-discovery
Summary: IntelliJ test discovery agent
Group: Development/Java

%description test-discovery
The IntelliJ test discovery Java agent for recording test coverage data.

%package offline
Summary: IntelliJ offline coverage runtime
Group: Development/Java

%description offline
The IntelliJ runtime for collecting coverage in offline instrumentation mode.

%prep
%setup -q
%patch0 -p1
# The Reporter build runs both tests that use its offline transformer.
rm test-kotlin/test-sources/test/com/intellij/rt/coverage/caseTests/OfflineAPITest.kt \
   test-kotlin/test-sources/test/com/intellij/rt/coverage/caseTests/OfflineInstrumentationTest.kt

%build
%gradle_publish -PcoverageVersion=%version -Pcoverage.rpmModule=agent

%install
%mvn_package :intellij-coverage-agent %{name}
%mvn_package :intellij-test-discovery-agent test-discovery
%mvn_package :intellij-coverage-offline offline
%gradle_register \
    --artifacts=intellij-coverage-agent,intellij-test-discovery-agent,intellij-coverage-offline
%gradle_install

%check
%gradle_check -PcoverageVersion=%version -Pcoverage.rpmModule=agent

%files -f .mfiles-%{name}
%doc LICENSE LICENSE-BSD-3-Clause LICENSE-LGPL-2.1-or-later

%files test-discovery -f .mfiles-test-discovery

%files offline -f .mfiles-offline

%changelog
* Sun Nov 29 2026 Ivan Khanas <xeno@altlinux.org> 1.0.777-alt1
- Package the IDEA coverage agent, test discovery agent and offline runtime.
