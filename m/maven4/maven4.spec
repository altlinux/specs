%define _unpackaged_files_terminate_build 1
%define upstream_version %{version}-rc-7

Name: maven4
Version: 4.0.0
Release: alt0.1

Summary: Apache Maven 4 libraries for embedded clients
License: Apache-2.0
Group: Development/Java
URL: https://maven.apache.org/
VCS: https://github.com/apache/maven
BuildArch: noarch

Source0: %name-%version.tar
Source1: upstream-revision
Patch0: 0001-Select-the-embedded-library-modules.patch
Patch1: 0002-Use-the-system-Guice-library-in-the-Maven-4-reactor.patch
Patch2: 0003-Resolve-Xpp3Dom-from-the-requested-Plexus-XML-depend.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: rpm-build-java
BuildRequires: maven-local
BuildRequires: java-17-openjdk-devel
BuildRequires: mvn(ch.qos.logback:logback-classic)
BuildRequires: mvn(com.fasterxml.woodstox:woodstox-core)
BuildRequires: mvn(com.google.inject:guice)
BuildRequires: mvn(commons-cli:commons-cli)
BuildRequires: mvn(eu.maveniverse.maven.domtrip:domtrip-core)
BuildRequires: mvn(eu.maveniverse.maven.domtrip:domtrip-maven)
BuildRequires: mvn(javax.inject:javax.inject)
BuildRequires: mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-failsafe-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires: mvn(org.apache.maven.resolver:maven-resolver-api:2.0.26)
BuildRequires: mvn(org.apache.maven.resolver:maven-resolver-connector-basic:2.0.26)
BuildRequires: mvn(org.apache.maven.resolver:maven-resolver-impl:2.0.26)
BuildRequires: mvn(org.apache.maven.resolver:maven-resolver-named-locks:2.0.26)
BuildRequires: mvn(org.apache.maven.resolver:maven-resolver-spi:2.0.26)
BuildRequires: mvn(org.apache.maven.resolver:maven-resolver-transport-apache:2.0.26)
BuildRequires: mvn(org.apache.maven.resolver:maven-resolver-transport-file:2.0.26)
BuildRequires: mvn(org.apache.maven.resolver:maven-resolver-util:2.0.26)
BuildRequires: mvn(org.apache.maven:maven-api-annotations:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-api-xml:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-xml:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-parent:pom:)
BuildRequires: mvn(org.codehaus.modello:modello-maven-plugin)
BuildRequires: mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires: mvn(org.codehaus.plexus:plexus-classworlds)
BuildRequires: mvn(org.codehaus.plexus:plexus-interpolation)
BuildRequires: mvn(org.codehaus.plexus:plexus-sec-dispatcher:4.3.0)
BuildRequires: mvn(org.codehaus.plexus:plexus-utils)
BuildRequires: mvn(org.codehaus.plexus:plexus-xml:4.2.1)
BuildRequires: mvn(org.codehaus.woodstox:stax2-api)
BuildRequires: mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
BuildRequires: mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires: mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires: mvn(org.jline:jansi-core:4.4.6)
BuildRequires: mvn(org.jline:jline-builtins:4.4.6)
BuildRequires: mvn(org.jline:jline-console-ui:4.4.6)
BuildRequires: mvn(org.jline:jline-console:4.4.6)
BuildRequires: mvn(org.jline:jline-reader:4.4.6)
BuildRequires: mvn(org.jline:jline-style:4.4.6)
BuildRequires: mvn(org.jline:jline-terminal-jni:4.4.6)
BuildRequires: mvn(org.jline:jline-terminal:4.4.6)
BuildRequires: mvn(org.ow2.asm:asm)
BuildRequires: mvn(org.slf4j:jul-to-slf4j:2)
BuildRequires: mvn(org.slf4j:slf4j-api:2)

%description
Apache Maven is a Java project management and build system.

%package lib
Summary: Apache Maven 4 API and implementation JARs for embedded clients
Group: Development/Java

%description lib
Maven 4 APIs, models and libraries for embedding Maven in applications.

%prep
%setup
%autopatch -p1

# Maven embeds the source revision in build.properties.
%pom_remove_plugin :buildnumber-maven-plugin impl/maven-core
%pom_remove_plugin :spotless-maven-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-doap-plugin
%pom_remove_plugin :jacoco-aggregator-maven-plugin

# The two BOM imports manage only test-scoped dependencies.
%pom_xpath_remove -r "pom:dependencies/pom:dependency[pom:scope='test']"
%pom_remove_dep org.junit:junit-bom
%pom_remove_dep org.mockito:mockito-bom

# Select the co-installable system major versions for embedded Maven.
%pom_xpath_set pom:properties/pom:resolverVersion 2.0.26
%pom_xpath_set pom:properties/pom:plexusXmlVersion 4.2.1
%pom_xpath_set pom:properties/pom:securityDispatcherVersion 4.3.0
%pom_xpath_set pom:properties/pom:jlineVersion 4.4.6
%pom_xpath_set pom:properties/pom:slf4jVersion 2
# Use the JNI terminal provider.
%pom_remove_dep org.jline:jline-terminal-ffm impl/maven-jline

# The MDO is a build-time attachment.
%mvn_package org.apache.maven:maven-api-model:mdo: __noinstall
# Build against the JARs supplied by maven4-xml.
%pom_disable_module maven-api-annotations api
%pom_disable_module maven-api-xml api
%pom_disable_module maven-xml impl
%mvn_package org.apache.maven:maven __noinstall
%mvn_package org.apache.maven:maven-api __noinstall
%mvn_package org.apache.maven:maven-impl-modules __noinstall
%mvn_package org.apache.maven:{*} lib
%mvn_file org.apache.maven:{*} maven4/@1
%mvn_compat_version org.apache.maven:{*} %upstream_version

%build
%mvn_build -s -f -j -- -DsessionRootDirectory="$PWD" \
  -DbuildNumber="$(cat %SOURCE1)"

%install
%mvn_install

%files lib -f .mfiles-lib
%doc LICENSE NOTICE

%changelog
* Wed Dec 02 2026 Ivan Khanas <xeno@altlinux.org> 4.0.0-alt0.1
- Initial build for ALT.
