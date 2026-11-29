%define _unpackaged_files_terminate_build 1

Name: r2dbc-spi
Version: 1.0.0
Release: alt1

Summary: Reactive Relational Database Connectivity service provider API
License: Apache-2.0
Group: Development/Java
URL: https://r2dbc.io/
VCS: https://github.com/r2dbc/r2dbc-spi
Source0: %name-%version.tar

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(org.apiguardian:apiguardian-api)
BuildRequires: mvn(com.google.code.findbugs:jsr305)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.codehaus.mojo:flatten-maven-plugin)
BuildRequires: mvn(org.junit:junit-bom:pom:)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires: mvn(org.reactivestreams:reactive-streams)

%description
R2DBC SPI defines the Java API implemented by reactive database drivers.

%prep
%setup -q
# The driver TCK depends on spring-jdbc. Spring itself needs the SPI.
%pom_disable_module r2dbc-spi-test
%pom_remove_plugin :maven-source-plugin r2dbc-spi
%pom_remove_plugin :maven-javadoc-plugin r2dbc-spi
%pom_add_dep org.apiguardian:apiguardian-api:1.1.2:test r2dbc-spi
%pom_xpath_set 'pom:project/pom:properties/pom:junit.version' 5.14.4
%pom_xpath_set 'pom:project/pom:properties/pom:assertj.version' 3.27.3
%pom_xpath_set 'pom:project/pom:properties/pom:reactive-streams.version' 1.0.4
managed='pom:project/pom:build/pom:pluginManagement/pom:plugins/pom:plugin'
%pom_xpath_set \
    "$managed[pom:artifactId='maven-compiler-plugin']/pom:version" 3.14.0
%pom_xpath_set \
    "$managed[pom:artifactId='maven-surefire-plugin']/pom:version" 3.5.6
%pom_xpath_set \
    "$managed[pom:artifactId='flatten-maven-plugin']/pom:version" 1.9.0

%build
%mvn_package :r2dbc-spi-parent %name
%mvn_package :r2dbc-spi %name
%mvn_build -s -j

%install
%mvn_install

%files -f .mfiles-%name
%doc LICENSE NOTICE

%changelog
* Mon Nov 23 2026 Ivan Khanas <xeno@altlinux.org> 1.0.0-alt1
- Initial build of the SPI for ALT.
