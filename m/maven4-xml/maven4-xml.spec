%define _unpackaged_files_terminate_build 1
%define upstream_version %{version}-rc-7

Name: maven4-xml
Version: 4.0.0
Release: alt0.1

Summary: Apache Maven 4 XML API and implementation
License: Apache-2.0
Group: Development/Java
URL: https://maven.apache.org/
VCS: https://github.com/apache/maven
BuildArch: noarch

Source0: %name-%version.tar
Patch0: 0001-Exclude-the-Maven-4-Plexus-Fixture-from-the-bootstrap.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: maven-local
BuildRequires: java-17-openjdk-devel
BuildRequires: mvn(com.fasterxml.woodstox:woodstox-core)
BuildRequires: mvn(org.apache.maven:maven-parent:pom:)
BuildRequires: mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-failsafe-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-surefire-plugin)
BuildRequires: mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires: mvn(org.codehaus.plexus:plexus-xml)
BuildRequires: mvn(org.codehaus.woodstox:stax2-api)
BuildRequires: mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires: mvn(org.junit:junit-bom:pom:)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires: mvn(org.openjdk.jmh:jmh-core)
BuildRequires: mvn(org.openjdk.jmh:jmh-generator-annprocess)

%description
The Maven 4 annotation and XML modules. This reactor builds with the
Plexus XML API available to Maven 3, supplying the Maven XML artifacts
needed to build Plexus XML 4 before the full Maven 4 reactor.

%prep
%setup
%autopatch -p1

%pom_disable_module compat
%pom_disable_module apache-maven
%pom_xpath_remove \
    "pom:modules/pom:module[not(text()='maven-api-annotations' or text()='maven-api-xml')]" \
    api
%pom_xpath_remove "pom:modules/pom:module[text()!='maven-xml']" impl

%pom_remove_plugin :spotless-maven-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-doap-plugin
%pom_remove_plugin :jacoco-aggregator-maven-plugin
%pom_remove_dep org.mockito:mockito-bom

# The installed parent POM also serves the full Maven 4 reactor libraries.
%pom_xpath_set pom:properties/pom:resolverVersion 2.0.26
%pom_xpath_set pom:properties/pom:plexusXmlVersion 4.2.1
%pom_xpath_set pom:properties/pom:securityDispatcherVersion 4.3.0
%pom_xpath_set pom:properties/pom:jlineVersion 4.4.6
%pom_xpath_set pom:properties/pom:slf4jVersion 2

%mvn_package org.apache.maven:{*} xml
%mvn_file org.apache.maven:{*} maven4-xml/@1
%mvn_compat_version org.apache.maven:{*} %upstream_version

%build
%mvn_build -s -j -- -DsessionRootDirectory="$PWD"

%install
%mvn_install

%files -f .mfiles-xml
%doc LICENSE NOTICE

%changelog
* Wed Dec 02 2026 Ivan Khanas <xeno@altlinux.org> 4.0.0-alt0.1
- Initial build for ALT.
