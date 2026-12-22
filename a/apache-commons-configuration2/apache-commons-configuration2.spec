%define _unpackaged_files_terminate_build 1

Name: apache-commons-configuration2
Version: 2.15.1
Release: alt1

Summary: Java configuration library
License: Apache-2.0
Group: Development/Java
URL: https://commons.apache.org/proper/commons-configuration/
VCS: https://github.com/apache/commons-configuration.git

Source0: %name-%version.tar
Patch0: 0001-servlet4-test-parameter-names.patch
Patch1: 0002-use-jexl-3.patch

BuildArch: noarch
BuildRequires(pre): rpm-macros-java
BuildRequires: maven-local
BuildRequires: java-21-openjdk-devel
BuildRequires: mvn(org.apache.commons:commons-parent:pom:)
BuildRequires: mvn(org.apache.commons:commons-lang3)
BuildRequires: mvn(org.apache.commons:commons-text)
BuildRequires: mvn(commons-logging:commons-logging)
BuildRequires: mvn(commons-beanutils:commons-beanutils)
BuildRequires: mvn(commons-codec:commons-codec)
BuildRequires: mvn(org.apache.commons:commons-jexl3)
BuildRequires: mvn(org.apache.commons:commons-vfs2)
BuildRequires: mvn(org.apache.httpcomponents:httpcore-nio)
BuildRequires: mvn(commons-io:commons-io)
BuildRequires: mvn(commons-jxpath:commons-jxpath)
BuildRequires: mvn(xml-resolver:xml-resolver)
BuildRequires: mvn(org.springframework:spring-core)
BuildRequires: mvn(org.springframework:spring-beans)
BuildRequires: mvn(org.springframework:spring-context)
BuildRequires: mvn(org.springframework:spring-test)
BuildRequires: mvn(javax.servlet:javax.servlet-api)
BuildRequires: mvn(jakarta.servlet:jakarta.servlet-api)
BuildRequires: mvn(org.yaml:snakeyaml)
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(org.junit-pioneer:junit-pioneer)
BuildRequires: mvn(org.mockito:mockito-core)
BuildRequires: mvn(jakarta.mail:jakarta.mail-api)
BuildRequires: mvn(org.eclipse.angus:angus-mail)
BuildRequires: mvn(org.apache.logging.log4j:log4j-1.2-api)
BuildRequires: mvn(org.apache.logging.log4j:log4j-core)
BuildRequires: mvn(org.codehaus.mojo:javacc-maven-plugin)

%description
Apache Commons Configuration provides an API for reading and combining
configuration from properties, XML, JSON, YAML and other sources.

%package javadoc
Summary: API documentation for %name
Group: Development/Documentation

%description javadoc
API documentation for Apache Commons Configuration.

%prep
%setup -q
%autopatch -p1
%pom_change_dep org.apache.commons:commons-jexl org.apache.commons:commons-jexl3:3.7.1
# The Checkstyle plugin is unavailable in Sisyphus and only validates style.
%pom_remove_plugin :maven-checkstyle-plugin
%pom_xpath_set pom:parent/pom:version 107
%pom_xpath_set pom:properties/pom:spring.version 7.0.11
%pom_change_dep javax.servlet:servlet-api javax.servlet:javax.servlet-api:4.0.1
%pom_change_dep com.sun.mail:mailapi jakarta.mail:jakarta.mail-api:2.1.5
%pom_add_dep org.eclipse.angus:angus-mail:2.0.5:test
%pom_xpath_set 'pom:build/pom:plugins/pom:plugin[pom:artifactId="javacc-maven-plugin"]/pom:version' 3.2.0
# The database test fixtures require Commons DBCP and DBUnit.
%pom_remove_dep org.apache.commons:commons-dbcp2
%pom_remove_dep org.apache.commons:commons-pool2
%pom_remove_dep org.hsqldb:hsqldb
%pom_remove_dep org.dbunit:dbunit
compiler_options='<configuration>
  <testExcludes>
    <testExclude>**/DatabaseConfigurationTestHelper.java</testExclude>
    <testExclude>**/TestDatabaseConfiguration.java</testExclude>
    <testExclude>**/TestDatabaseConfigurationEvents.java</testExclude>
  </testExcludes>
</configuration>'
%pom_add_plugin :maven-compiler-plugin . "$compiler_options"
# Test code uses Commons Logging. The old SLF4J test bindings are optional.
%pom_remove_dep org.slf4j:slf4j-api
%pom_remove_dep org.slf4j:slf4j-ext
%pom_remove_dep org.slf4j:slf4j-log4j12
%pom_remove_dep org.slf4j:slf4j-nop

%build
%mvn_package :commons-configuration2 %name
%mvn_build -s -- -Ddoclint=none

%install
%mvn_install

%files -f .mfiles-%name
%doc LICENSE.txt NOTICE.txt RELEASE-NOTES.txt

%files javadoc -f .mfiles-javadoc

%changelog
* Thu Dec 10 2026 Ivan Khanas <xeno@altlinux.org> 2.15.1-alt1
- Initial build for ALT.
