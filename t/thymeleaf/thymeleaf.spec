%define _unpackaged_files_terminate_build 1

Name: thymeleaf
Version: 3.1.7
Release: alt1

Summary: Java template engine for HTML, XML and text
License: Apache-2.0
Group: Development/Java
URL: https://www.thymeleaf.org/
VCS: https://github.com/thymeleaf/thymeleaf.git
Source: %name-%version.tar
Patch: 0001-test-large-inputs-on-32-bit-openjdk.patch
BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: maven-surefire-provider-junit5
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires: mvn(com.fasterxml.jackson.datatype:jackson-datatype-jdk8)
BuildRequires: mvn(com.fasterxml.jackson.datatype:jackson-datatype-jsr310)
BuildRequires: mvn(com.fasterxml.jackson.module:jackson-module-parameter-names)
BuildRequires: mvn(commons-io:commons-io)
BuildRequires: mvn(jakarta.servlet:jakarta.servlet-api)
BuildRequires: mvn(javax.servlet:javax.servlet-api)
BuildRequires: mvn(ognl:ognl)
BuildRequires: mvn(org.apache.commons:commons-lang3)
BuildRequires: mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-failsafe-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-javadoc-plugin)
BuildRequires: mvn(org.apache.tomcat.embed:tomcat-embed-core)
BuildRequires: mvn(org.attoparser:attoparser)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(org.mockito:mockito-core)
BuildRequires: mvn(org.slf4j:slf4j-api:2)
BuildRequires: mvn(org.unbescape:unbescape)

%description
Thymeleaf is a Java template engine for applications that generate HTML,
XML, JavaScript and other text content.

%package testing
Summary: Framework for testing Thymeleaf templates
Group: Development/Java

%description testing
Utilities used to build and execute tests for Thymeleaf templates.

%package javadoc
Summary: API documentation for Thymeleaf
Group: Development/Documentation

%description javadoc
API documentation for Thymeleaf and its template testing library.

%prep
%setup
%patch -p1
%pom_xpath_set '/pom:project/pom:properties/pom:ognl.version' 3.4.18
%pom_xpath_set '/pom:project/pom:properties/pom:tomcat10.version' 10.1.62
%pom_xpath_remove '/pom:project/pom:profiles/pom:profile[pom:id="releases"]'
%pom_xpath_remove '/pom:project/pom:distributionManagement'
%pom_xpath_remove '/pom:project/pom:modules/pom:module[text()="examples" or text()="dist"]'
%pom_xpath_remove '/pom:project/pom:modules/pom:module[starts-with(text(), "thymeleaf-spring") or starts-with(text(), "thymeleaf-extras-spring")]' lib
%pom_xpath_remove '/pom:project/pom:modules/pom:module[starts-with(text(), "thymeleaf-testing-spring")]' lib/testing
%pom_xpath_remove '/pom:project/pom:modules/pom:module[starts-with(text(), "thymeleaf-tests-spring")]' tests
%pom_xpath_remove '/pom:project/pom:dependencyManagement/pom:dependencies/pom:dependency[pom:artifactId="jackson-bom" or pom:artifactId="reactor-bom" or pom:artifactId="netty-bom" or pom:artifactId="log4j-bom"]'
%pom_xpath_inject '/pom:project/pom:dependencyManagement/pom:dependencies' '<dependency><groupId>com.fasterxml.jackson.core</groupId><artifactId>jackson-databind</artifactId><version>2.22.4</version></dependency>'
%pom_xpath_inject '/pom:project/pom:dependencyManagement/pom:dependencies' '<dependency><groupId>com.fasterxml.jackson.datatype</groupId><artifactId>jackson-datatype-jdk8</artifactId><version>2.22.1</version></dependency>'
%pom_xpath_inject '/pom:project/pom:dependencyManagement/pom:dependencies' '<dependency><groupId>com.fasterxml.jackson.datatype</groupId><artifactId>jackson-datatype-jsr310</artifactId><version>2.22.1</version></dependency>'
%pom_xpath_inject '/pom:project/pom:dependencyManagement/pom:dependencies' '<dependency><groupId>com.fasterxml.jackson.module</groupId><artifactId>jackson-module-parameter-names</artifactId><version>2.22.1</version></dependency>'
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-source-plugin lib
%pom_remove_plugin :maven-source-plugin lib/thymeleaf
%pom_remove_plugin :maven-source-plugin lib/testing/thymeleaf-testing
%pom_remove_plugin :maven-assembly-plugin
%mvn_package :::sources: __noinstall
%mvn_package :thymeleaf
%mvn_package :thymeleaf-parent
%mvn_package :thymeleaf-lib
%mvn_package :thymeleaf-testing testing
%mvn_package :thymeleaf-testing-lib testing
%mvn_package :thymeleaf-tests __noinstall
%mvn_package :thymeleaf-tests-core __noinstall

%build
# The core engine and template tests work without Spring libraries.
# The separate integrations require Spring and Spring Security 5 or 6.
%mvn_build -s -- -pl :thymeleaf,:thymeleaf-testing,:thymeleaf-tests-core -am \
    -Ddoclint=none

%install
%mvn_install

%files -f .mfiles
%doc LICENSE.txt NOTICE.txt

%files testing -f .mfiles-testing

%files javadoc -f .mfiles-javadoc

%changelog
* Wed Dec 09 2026 Ivan Khanas <xeno@altlinux.org> 3.1.7-alt1
- Initial build for ALT.
