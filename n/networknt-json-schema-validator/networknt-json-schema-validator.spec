%define _unpackaged_files_terminate_build 1

Name: networknt-json-schema-validator
Version: 3.0.9
Release: alt1
Summary: JSON Schema validator for Java
License: Apache-2.0
Group: Development/Java
URL: https://github.com/networknt/json-schema-validator
VCS: https://github.com/networknt/json-schema-validator.git

Source0: %name-%version.tar
Patch0: 0001-Use-Joni-for-ECMAScript-regular-expressions.patch
Patch1: 0002-Avoid-recursive-regular-expression-matching-in-test-discovery.patch

BuildArch: noarch
BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(com.ethlo.time:itu)
BuildRequires: mvn(tools.jackson.core:jackson-databind)
BuildRequires: mvn(tools.jackson.dataformat:jackson-dataformat-yaml)
BuildRequires: mvn(org.jruby.joni:joni)
BuildRequires: mvn(org.jruby.jcodings:jcodings)
BuildRequires: mvn(org.slf4j:slf4j-api:2)
BuildRequires: mvn(ch.qos.logback:logback-classic)
BuildRequires: mvn(org.hamcrest:hamcrest)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires: mvn(org.openjdk.jmh:jmh-core)
BuildRequires: mvn(org.openjdk.jmh:jmh-generator-annprocess)
BuildRequires: mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires: mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires: mvn(org.moditect:moditect-maven-plugin)

%description
The networknt validator implements JSON Schema drafts 4, 6, 7, 2019-09
and 2020-12. It supports JSON and YAML input and configurable regular
expression engines.

%package javadoc
Summary: API documentation for the networknt JSON Schema validator
Group: Development/Documentation

%description javadoc
API documentation for the networknt JSON Schema validator.

%prep
%setup
%autopatch -p1
rm src/{main,test}/java/com/networknt/schema/regex/GraalJS*.java
%pom_remove_dep org.graalvm.js:js-language
%pom_remove_dep org.graalvm.truffle:truffle-runtime
%pom_remove_dep org.graalvm.sdk:graal-sdk
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :jacoco-maven-plugin
# Use the packaged Surefire reporters and keep the artifact-boundary test.
%pom_xpath_remove 'pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId="maven-surefire-plugin"]/pom:configuration'
%pom_xpath_remove 'pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId="maven-surefire-plugin"]/pom:dependencies'
# Sisyphus ships the Jupiter artifacts from JUnit 5 without a standalone BOM.
%pom_xpath_remove 'pom:project/pom:dependencyManagement'
%pom_xpath_set pom:project/pom:properties/pom:version.junit 5.14.4
%pom_xpath_inject 'pom:project/pom:dependencies/pom:dependency[pom:artifactId="junit-jupiter-engine" or pom:artifactId="junit-jupiter-params"]' '<version>${version.junit}</version>'
# Select the SLF4J 2 compatibility coordinate used by the packaged Logback.
%pom_xpath_set pom:project/pom:properties/pom:version.slf4j 2
%pom_xpath_set pom:project/pom:properties/pom:version.jackson 3.3.0

%build
%mvn_build

%install
%mvn_install

%files -f .mfiles
%doc LICENSE NOTICE

%files javadoc -f .mfiles-javadoc

%changelog
* Thu Nov 26 2026 Ivan Khanas <xeno@altlinux.org> 3.0.9-alt1
- Initial build for ALT.
