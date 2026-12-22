%define _unpackaged_files_terminate_build 1

Name: java-sarif
Version: 2.1
Release: alt1

Summary: Java object model for SARIF 2.1.0 with 64-bit integers
License: MIT
Group: Development/Java
URL: https://github.com/NationalSecurityAgency/ghidra-data
VCS: https://github.com/NationalSecurityAgency/ghidra-data.git
Source: %name-%version.tar
BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires: maven-surefire-provider-junit5
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(org.apache.maven.plugins:maven-javadoc-plugin)

%description
Java classes for reading and writing SARIF 2.1.0 documents with Jackson.
The Ghidra distribution of the library supports 64-bit integer fields,
including binary addresses.

%package javadoc
Summary: API documentation for %name
Group: Development/Documentation

%description javadoc
API documentation for the Java SARIF object model.

%prep
%setup
# The official source archive already contains the modified Java model.
%pom_remove_plugin :maven-clean-plugin
%pom_remove_plugin org.jsonschema2pojo:jsonschema2pojo-maven-plugin
%pom_xpath_remove '/pom:project/pom:profiles'
%pom_xpath_remove '/pom:project/pom:distributionManagement'
%pom_xpath_set '/pom:project/pom:properties/pom:versions.jackson-core' 2.22.4
%pom_xpath_set '/pom:project/pom:properties/pom:versions.jackson-databind' 2.22.4
%pom_xpath_set '/pom:project/pom:properties/pom:versions.jackson-annotations' 2.23
%pom_xpath_set '/pom:project/pom:properties/pom:versions.junit-jupiter' 5.14.4
%pom_xpath_set '/pom:project/pom:properties/pom:versions.assertj' 3.27.3

%build
%mvn_build -s -- -Ddoclint=none

%install
%mvn_install

%files -f .mfiles-java-sarif
%doc LICENSE

%files javadoc -f .mfiles-javadoc

%changelog
* Wed Dec 09 2026 Ivan Khanas <xeno@altlinux.org> 2.1-alt1
- Initial build for ALT.
