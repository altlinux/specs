%define _unpackaged_files_terminate_build 1

Name: cucumber-jvm
Version: 8.0.4
Release: alt1

Summary: Behaviour driven development for the JVM
License: MIT
Group: Development/Java
URL: https://cucumber.io/
VCS: https://github.com/cucumber/cucumber-jvm.git
BuildArch: noarch

Source: %name-%version.tar
Patch0: %name-system-diffutils.patch
Patch1: 0001-Omit-the-bundled-HTML-reporter-from-the-IDE-build.patch
Patch2: %name-system-ejb-api.patch
Patch3: cucumber-jvm-jspecify-nullable.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(com.google.errorprone:error_prone_core)
BuildRequires: mvn(com.google.guava:guava)
BuildRequires: mvn(com.google.inject:guice:7.0.0)
BuildRequires: mvn(io.cucumber:ci-environment)
BuildRequires: mvn(io.cucumber:compatibility-kit)
BuildRequires: mvn(io.cucumber:cucumber-expressions)
BuildRequires: mvn(io.cucumber:cucumber-json-formatter)
BuildRequires: mvn(io.cucumber:cucumber-parent:pom:)
BuildRequires: mvn(io.cucumber:gherkin)
BuildRequires: mvn(io.cucumber:junit-xml-formatter)
BuildRequires: mvn(io.cucumber:messages)
BuildRequires: mvn(io.cucumber:messages-ndjson)
BuildRequires: mvn(io.cucumber:pretty-formatter)
BuildRequires: mvn(io.cucumber:query)
BuildRequires: mvn(io.cucumber:tag-expressions)
BuildRequires: mvn(io.cucumber:teamcity-formatter)
BuildRequires: mvn(io.cucumber:testng-xml-formatter)
BuildRequires: mvn(io.cucumber:usage-formatter)
BuildRequires: mvn(io.github.java-diff-utils:java-diff-utils)
BuildRequires: mvn(jakarta.activation:jakarta.activation-api)
BuildRequires: mvn(jakarta.ejb:jakarta.ejb-api)
BuildRequires: jakarta-cdi-api
BuildRequires: mvn(jakarta.inject:jakarta.inject-api)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(net.jodah:typetools)
BuildRequires: mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires: mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-install-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-javadoc-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-resources-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-source-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-surefire-plugin)
BuildRequires: mvn(org.apiguardian:apiguardian-api)
BuildRequires: mvn(org.assertj:assertj-bom:pom:)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires: mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires: mvn(org.eclipse.ee4j:project:pom:)
BuildRequires: mvn(org.freemarker:freemarker)
BuildRequires: mvn(org.hamcrest:hamcrest)
BuildRequires: mvn(org.jacoco:jacoco-maven-plugin)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-maven-plugin)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires: mvn(org.jsoup:jsoup)
BuildRequires: mvn(org.jspecify:jspecify)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter:6.1.3)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-params:6.1.3)
BuildRequires: mvn(org.junit.platform:junit-platform-engine:6.1.3)
BuildRequires: mvn(org.junit.platform:junit-platform-launcher:6.1.3)
BuildRequires: mvn(org.junit.platform:junit-platform-suite:6.1.3)
BuildRequires: mvn(org.junit.platform:junit-platform-testkit:6.1.3)
BuildRequires: mvn(org.junit.vintage:junit-vintage-engine:6.1.3)
BuildRequires: mvn(org.junit:junit-bom:pom:6.1.3)
BuildRequires: mvn(org.mockito:mockito-core)
BuildRequires: mvn(org.mockito:mockito-junit-jupiter)
BuildRequires: mvn(org.picocontainer:picocontainer)
BuildRequires: mvn(org.reactivestreams:reactive-streams)
BuildRequires: mvn(org.skyscreamer:jsonassert)
BuildRequires: mvn(org.springframework:spring-context-support)
BuildRequires: mvn(org.springframework:spring-test)
BuildRequires: mvn(org.testng:testng)
BuildRequires: mvn(org.xmlunit:xmlunit-core)
BuildRequires: mvn(org.xmlunit:xmlunit-matchers)
BuildRequires: mvn(tools.jackson.core:jackson-databind)
BuildRequires: mvn(tools.jackson:jackson-bom:pom:)

%description
Cucumber executes specifications written in plain language. This package
contains the common Maven parent metadata for its JVM implementation.

%package bom
Summary: Bill of materials for Cucumber JVM
Group: Development/Java

%description bom
Bill of materials for Cucumber JVM.

%package core
Summary: Core runtime for Cucumber JVM
Group: Development/Java

%description core
Core runtime for Cucumber JVM.

%package gherkin
Summary: Gherkin interface for Cucumber JVM
Group: Development/Java

%description gherkin
Gherkin interface for Cucumber JVM.

%package gherkin-messages
Summary: Gherkin message parser for Cucumber JVM
Group: Development/Java

%description gherkin-messages
Gherkin message parser for Cucumber JVM.

%package guice
Summary: Guice integration for Cucumber JVM
Group: Development/Java

%description guice
Guice integration for Cucumber JVM.

%package jakarta-cdi
Summary: Jakarta CDI integration for Cucumber JVM
Group: Development/Java

%description jakarta-cdi
Jakarta CDI integration for Cucumber JVM.

%package jakarta-openejb
Summary: Jakarta OpenEJB integration for Cucumber JVM
Group: Development/Java

%description jakarta-openejb
Jakarta OpenEJB integration for Cucumber JVM.

%package java8
Summary: Java lambda bindings for Cucumber JVM
Group: Development/Java

%description java8
Java lambda bindings for Cucumber JVM.

%package java
Summary: Java annotation bindings for Cucumber JVM
Group: Development/Java

%description java
Java annotation bindings for Cucumber JVM.

%package junit
Summary: JUnit 4 integration for Cucumber JVM
Group: Development/Java

%description junit
JUnit 4 integration for Cucumber JVM.

%package junit-platform-engine
Summary: JUnit Platform engine for Cucumber JVM
Group: Development/Java

%description junit-platform-engine
JUnit Platform engine for Cucumber JVM.

%package picocontainer
Summary: PicoContainer integration for Cucumber JVM
Group: Development/Java

%description picocontainer
PicoContainer integration for Cucumber JVM.

%package plugin
Summary: Plugin API for Cucumber JVM
Group: Development/Java

%description plugin
Plugin API for Cucumber JVM.

%package spring
Summary: Spring integration for Cucumber JVM
Group: Development/Java

%description spring
Spring integration for Cucumber JVM.

%package testng
Summary: TestNG integration for Cucumber JVM
Group: Development/Java

%description testng
TestNG integration for Cucumber JVM.

%package datatable
Summary: Data table API for Cucumber JVM
Group: Development/Java

%description datatable
Data table API for Cucumber JVM.

%package datatable-matchers
Summary: Data table matchers for Cucumber JVM
Group: Development/Java

%description datatable-matchers
Data table matchers for Cucumber JVM.

%package docstring
Summary: Docstring API for Cucumber JVM
Group: Development/Java

%description docstring
Docstring API for Cucumber JVM.

%package javadoc
Summary: API documentation for Cucumber JVM
Group: Development/Documentation

%description javadoc
API documentation for Cucumber JVM.

%prep
%setup
%autopatch -p1
%pom_xpath_remove "pom:modules/pom:module[text()='cucumber-archetype']"
# Keep the offline build independent of the optional Checkstyle lint goal.
%pom_remove_plugin org.apache.maven.plugins:maven-checkstyle-plugin

# Keep all parent Error Prone checks while leaving compiler warnings as warnings.
compiler_args=$(sed -n '/<compilerArgs>/,/<\/compilerArgs>/{ /<arg>-Werror<\/arg>/d; s/<compilerArgs>/<compilerArgs combine.self="override">/; p; }' /usr/share/maven-poms/cucumber-parent/cucumber-parent.pom)
%pom_xpath_inject pom:project/pom:build/pom:pluginManagement/pom:plugins \
    "<plugin><artifactId>maven-compiler-plugin</artifactId><configuration>$compiler_args</configuration></plugin>"

# Keep ordinary tests. These suites require containers/frameworks absent in Hasher.
%pom_remove_dep io.vertx:vertx-junit5 cucumber-core
%pom_remove_dep io.vertx:vertx-web cucumber-core
%pom_xpath_inject pom:project/pom:build/pom:plugins '<plugin>
  <artifactId>maven-compiler-plugin</artifactId>
  <configuration><testExcludes><testExclude>**/UrlOutputStreamTest.java</testExclude></testExcludes></configuration>
</plugin>' cucumber-core
%pom_remove_dep org.jboss.weld.se:weld-se-core cucumber-jakarta-cdi
%pom_remove_dep org.apache.tomee:openejb-core cucumber-jakarta-openejb
%pom_xpath_inject pom:project/pom:properties \
    '<maven.test.skip>true</maven.test.skip>' cucumber-jakarta-cdi \
    cucumber-jakarta-openejb
%pom_remove_dep org.junit.support:testng-engine cucumber-testng
%pom_xpath_inject \
    "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-surefire-plugin']/pom:configuration" \
    '<excludes combine.children="append"><exclude>**/RunWithTestNgEngineTest.java</exclude></excludes>' \
    cucumber-testng
# Use the system library rather than relocating a bundled private copy.
%pom_change_dep com.googlecode.java-diff-utils:diffutils \
    io.github.java-diff-utils:java-diff-utils datatable
%pom_xpath_set pom:properties/pom:diffutils.version 4.12 datatable
%pom_remove_plugin org.apache.maven.plugins:maven-shade-plugin datatable

%mvn_package io.cucumber:cucumber-jvm
%mvn_package io.cucumber:cucumber-bom bom
%mvn_package io.cucumber:cucumber-core core
%mvn_package io.cucumber:cucumber-gherkin gherkin
%mvn_package io.cucumber:cucumber-gherkin-messages gherkin-messages
%mvn_package io.cucumber:cucumber-guice guice
%mvn_package io.cucumber:cucumber-jakarta-cdi jakarta-cdi
%mvn_package io.cucumber:cucumber-jakarta-openejb jakarta-openejb
%mvn_package io.cucumber:cucumber-java8 java8
%mvn_package io.cucumber:cucumber-java java
%mvn_package io.cucumber:cucumber-junit junit
%mvn_package io.cucumber:cucumber-junit-platform-engine junit-platform-engine
%mvn_package io.cucumber:cucumber-picocontainer picocontainer
%mvn_package io.cucumber:cucumber-plugin plugin
%mvn_package io.cucumber:cucumber-spring spring
%mvn_package io.cucumber:cucumber-testng testng
%mvn_package io.cucumber:datatable datatable
%mvn_package io.cucumber:datatable-matchers datatable-matchers
%mvn_package io.cucumber:docstring docstring
%pom_xpath_inject pom:project/pom:properties \
    '<project.Automatic-Module-Name>io.cucumber.kotlin.java8</project.Automatic-Module-Name>' \
    cucumber-kotlin-java8
%mvn_package io.cucumber:compatibility __noinstall
%mvn_package io.cucumber:cucumber-kotlin-java8 __noinstall

%build
# Site and deploy are absent from the offline RPM lifecycle.
%mvn_build -s -- -Denforcer.skipRules=RequirePluginVersions \
    -Pinclude-extra-modules

%install
%mvn_install

%files -f .mfiles
%doc LICENSE

%files bom -f .mfiles-bom

%files core -f .mfiles-core

%files gherkin -f .mfiles-gherkin

%files gherkin-messages -f .mfiles-gherkin-messages

%files guice -f .mfiles-guice

%files jakarta-cdi -f .mfiles-jakarta-cdi

%files jakarta-openejb -f .mfiles-jakarta-openejb

%files java8 -f .mfiles-java8

%files java -f .mfiles-java

%files junit -f .mfiles-junit

%files junit-platform-engine -f .mfiles-junit-platform-engine

%files picocontainer -f .mfiles-picocontainer

%files plugin -f .mfiles-plugin

%files spring -f .mfiles-spring

%files testng -f .mfiles-testng

%files datatable -f .mfiles-datatable

%files datatable-matchers -f .mfiles-datatable-matchers

%files docstring -f .mfiles-docstring

%files javadoc -f .mfiles-javadoc

%changelog
* Wed Nov 11 2026 Ivan Khanas <xeno@altlinux.org> 8.0.4-alt1
- Initial build for ALT.
