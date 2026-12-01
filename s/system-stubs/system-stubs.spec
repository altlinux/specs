%define _unpackaged_files_terminate_build 1

Name: system-stubs
Version: 2.1.8
Release: alt1

Summary: Test doubles for Java system resources
License: MIT
Group: Development/Java
URL: https://github.com/webcompere/system-stubs
VCS: https://github.com/webcompere/system-stubs.git

Source0: %{name}-%{version}.tar

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-17-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(org.apache.commons:commons-lang3)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires: mvn(org.mockito:mockito-junit-jupiter)
BuildRequires: mvn(net.bytebuddy:byte-buddy)
BuildRequires: mvn(net.bytebuddy:byte-buddy-agent)
BuildRequires: mvn(com.github.spotbugs:spotbugs-annotations)
BuildRequires: mvn(org.apache.maven.plugins:maven-javadoc-plugin)
BuildRequires: mvn(org.jacoco:jacoco-maven-plugin)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.testng:testng)
BuildRequires: mvn(org.junit-pioneer:junit-pioneer)

%description
System Stubs provides Java test doubles for system properties, environment
variables, standard input/output, and process exit. It includes core APIs and
integrations for JUnit 4, JUnit 5, and TestNG.

%package interceptor
Summary: System Stubs Interceptor module
Group: Development/Java

%description interceptor
Interceptor support module for System Stubs.

%package core
Summary: System Stubs Core module
Group: Development/Java

%description core
Core library module for System Stubs.

%package junit4
Summary: System Stubs JUnit 4 integration
Group: Development/Java

%description junit4
JUnit 4 integration module for System Stubs.

%package jupiter
Summary: System Stubs JUnit Jupiter integration
Group: Development/Java

%description jupiter
JUnit Jupiter integration module for System Stubs.

%package testng
Summary: System Stubs TestNG integration
Group: Development/Java

%description testng
TestNG integration module for System Stubs.

%package javadoc
Summary: API documentation for %{name}
Group: Development/Java

%description javadoc
Javadocs for System Stubs modules.

%prep
%setup -q
%pom_xpath_set pom:version.maven-javadoc-plugin 3.12.0
# Compile the compatibility test with the packaged JUnit Pioneer.
%pom_xpath_set \
    'pom:dependencies/pom:dependency[pom:artifactId="junit-pioneer"]/pom:version' \
    2.3.0 system-stubs-jupiter
# The Spring example still needs unavailable integration-test providers.
%pom_remove_dep com.github.tomakehurst:wiremock system-stubs-jupiter
%pom_remove_dep org.springframework.boot:spring-boot-starter-web \
    system-stubs-jupiter
%pom_remove_dep org.springframework.boot:spring-boot-starter-test \
    system-stubs-jupiter
%pom_remove_dep io.rest-assured:rest-assured system-stubs-jupiter
%pom_remove_dep org.eclipse.jetty:jetty-server system-stubs-jupiter
%pom_remove_dep org.eclipse.jetty:jetty-servlet system-stubs-jupiter
%pom_remove_dep org.eclipse.jetty:jetty-servlets system-stubs-jupiter
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin:3.13.0 \
    system-stubs-jupiter
%pom_xpath_inject \
    'pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId="maven-compiler-plugin"]' \
    '<configuration><testExcludes><testExclude>**/SpringAppWithDynamicPropertiesTest.java</testExclude></testExcludes></configuration>' \
    system-stubs-jupiter
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :nexus-staging-maven-plugin
# Checkstyle and SpotBugs Maven plugins are unavailable in Sisyphus.
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :spotbugs-maven-plugin
%pom_xpath_set \
    'pom:build/pom:pluginManagement/pom:plugins/pom:plugin[pom:artifactId="jacoco-maven-plugin"]/pom:version' \
    0.8.14
%mvn_package :system-stubs-parent %{name}
%mvn_package :system-stubs-interceptor interceptor
%mvn_package :system-stubs-core core
%mvn_package :system-stubs-junit4 junit4
%mvn_package :system-stubs-jupiter jupiter
%mvn_package :system-stubs-testng testng
%mvn_package :::sources: __noinstall

%build
%mvn_build -s

%install
%mvn_install

%files -f .mfiles-%{name}
%doc LICENSE History.md

%files interceptor -f .mfiles-interceptor
%files core -f .mfiles-core
%files junit4 -f .mfiles-junit4
%files jupiter -f .mfiles-jupiter
%files testng -f .mfiles-testng

%files javadoc -f .mfiles-javadoc

%changelog
* Sat Nov 14 2026 Ivan Khanas <xeno@altlinux.org> 2.1.8-alt1
- Initial build for ALT.
