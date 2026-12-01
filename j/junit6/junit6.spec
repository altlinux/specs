%define _unpackaged_files_terminate_build 1

Name: junit6
Version: 6.1.3
Release: alt1

Summary: JUnit 6 testing libraries
License: EPL-2.0
Group: Development/Java
URL: https://junit.org/
VCS: https://github.com/junit-team/junit-framework.git

Source0: %name-%version.tar
Source1: JRE.java
Patch0: junit6-system-module-names.patch
Patch1: junit6-system-gradle.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: java-21-openjdk-devel
BuildRequires: xgradle
BuildRequires: mvn(de.siegmar:fastcsv)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.apiguardian:apiguardian-api)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-gradle-plugin)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-reflect)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm)
BuildRequires: mvn(org.jspecify:jspecify)
BuildRequires: mvn(org.opentest4j:opentest4j)

%description
JUnit Jupiter dependency aggregate with the API, engine and parameterized tests.
The JUnit 6 Maven coordinates are qualified for installation alongside JUnit 5.

%package bom
Summary: Dependency versions for JUnit 6
Group: Development/Java

%description bom
JUnit 6 bill of materials for Maven.

%package jupiter-api
Summary: JUnit Jupiter test API
Group: Development/Java

%description jupiter-api
JUnit Jupiter API for writing and extending tests.

%package jupiter-engine
Summary: JUnit Jupiter test engine
Group: Development/Java

%description jupiter-engine
JUnit Platform engine for running Jupiter tests.

%package jupiter-migrationsupport
Summary: JUnit 4 migration support for JUnit Jupiter
Group: Development/Java

%description jupiter-migrationsupport
JUnit 4 rule and annotation support for migration to JUnit Jupiter.

%package jupiter-params
Summary: JUnit Jupiter parameterized tests
Group: Development/Java

%description jupiter-params
Arguments and providers for Jupiter parameterized tests.

%package platform-commons
Summary: JUnit Platform shared utilities
Group: Development/Java

%description platform-commons
Shared utilities for the JUnit Platform.

%package platform-engine
Summary: JUnit Platform engine API
Group: Development/Java

%description platform-engine
JUnit Platform API for implementing test engines.

%package platform-launcher
Summary: JUnit Platform launcher
Group: Development/Java

%description platform-launcher
JUnit Platform API for discovering and running tests.

%package platform-suite
Summary: JUnit Platform suite aggregate
Group: Development/Java

%description platform-suite
JUnit Platform dependency aggregate with the suite API and engine.

%package platform-suite-api
Summary: JUnit Platform suite API
Group: Development/Java

%description platform-suite-api
JUnit Platform API for declaring test suites.

%package platform-suite-engine
Summary: JUnit Platform suite engine
Group: Development/Java

%description platform-suite-engine
JUnit Platform engine for running test suites.

%package platform-testkit
Summary: JUnit Platform test kit
Group: Development/Java

%description platform-testkit
JUnit Platform fixtures and assertions for testing engines.

%package vintage-engine
Summary: JUnit Vintage engine
Group: Development/Java

%description vintage-engine
JUnit Platform engine for running JUnit 3 and JUnit 4 tests.

%prep
%setup -q
%autopatch -p1
install -m 0644 %SOURCE1 \
    junit-jupiter-api/src/main/java/org/junit/jupiter/api/condition/JRE.java

%build
%gradle_publish

%install
%mvn_compat_version org.junit:* %version
%mvn_compat_version org.junit.jupiter:* %version
%mvn_compat_version org.junit.platform:* %version
%mvn_compat_version org.junit.vintage:* %version
%mvn_package :junit-jupiter %name
%mvn_package :junit-bom bom
%mvn_package :junit-jupiter-api jupiter-api
%mvn_package :junit-jupiter-engine jupiter-engine
%mvn_package :junit-jupiter-migrationsupport jupiter-migrationsupport
%mvn_package :junit-jupiter-params jupiter-params
%mvn_package :junit-platform-commons platform-commons
%mvn_package :junit-platform-engine platform-engine
%mvn_package :junit-platform-launcher platform-launcher
%mvn_package :junit-platform-suite platform-suite
%mvn_package :junit-platform-suite-api platform-suite-api
%mvn_package :junit-platform-suite-engine platform-suite-engine
%mvn_package :junit-platform-testkit platform-testkit
%mvn_package :junit-vintage-engine vintage-engine
%gradle_register
# Keep the BOM as an unmodified POM in the XMvn resolver.
%mvn_artifact -Dtype=pom \
    %_mavenrepolocal/repository/org/junit/junit-bom/%version/junit-bom-%version.pom
%gradle_install

%check
%gradle_check

%files -f .mfiles-%name
%doc LICENSE.md

%files bom -f .mfiles-bom

%files jupiter-api -f .mfiles-jupiter-api

%files jupiter-engine -f .mfiles-jupiter-engine

%files jupiter-migrationsupport -f .mfiles-jupiter-migrationsupport

%files jupiter-params -f .mfiles-jupiter-params

%files platform-commons -f .mfiles-platform-commons

%files platform-engine -f .mfiles-platform-engine

%files platform-launcher -f .mfiles-platform-launcher

%files platform-suite -f .mfiles-platform-suite

%files platform-suite-api -f .mfiles-platform-suite-api

%files platform-suite-engine -f .mfiles-platform-suite-engine

%files platform-testkit -f .mfiles-platform-testkit

%files vintage-engine -f .mfiles-vintage-engine

%changelog
* Sat Nov 28 2026 Ivan Khanas <xeno@altlinux.org> 6.1.3-alt1
- Initial build for ALT.
