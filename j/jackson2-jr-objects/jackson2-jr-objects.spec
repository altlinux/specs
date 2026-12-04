%define _unpackaged_files_terminate_build 1

Name: jackson2-jr-objects
Version: 2.23.0
Release: alt1

Summary: Lightweight data binding for the Jackson 2 streaming API
License: Apache-2.0
Group: Development/Java
URL: https://github.com/FasterXML/jackson-jr
VCS: https://github.com/FasterXML/jackson-jr

Source0: jackson-jr-%version.tar
Source1: jackson-jr-generate-package-version.py

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: python3
BuildRequires: mvn(com.fasterxml.jackson:jackson-base:pom:)
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires: mvn(org.moditect:moditect-maven-plugin)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)

BuildArch: noarch

%description
Jackson Jr Objects reads and writes beans, maps and typed collections through
the Jackson 2 streaming API. It provides the com.fasterxml.jackson.jr namespace.

%package javadoc
Summary: API documentation for Jackson Jr Objects 2
Group: Development/Java

%description javadoc
API documentation for the Jackson 2 edition of Jackson Jr Objects.

%prep
%setup -q -n jackson-jr-%version
# Use the Jackson 2 parent currently provided by Sisyphus.
%pom_xpath_set pom:parent/pom:version 2.22.4
%pom_remove_plugin org.jacoco:jacoco-maven-plugin
%pom_remove_plugin com.google.code.maven-replacer-plugin:replacer jr-objects
%pom_remove_plugin org.cyclonedx:cyclonedx-maven-plugin jr-objects
%pom_remove_plugin org.gradlex:gradle-module-metadata-maven-plugin jr-objects
%mvn_package com.fasterxml.jackson.jr:jackson-jr-parent:pom:%version default
%mvn_package com.fasterxml.jackson.jr:jackson-jr-objects default

%build
python3 %SOURCE1 --source-root "$PWD"
%mvn_build -s -- -pl jr-objects -am

%install
%mvn_install

%files -f .mfiles-default
%doc LICENSE

%files javadoc -f .mfiles-javadoc

%changelog
* Wed Dec 02 2026 Ivan Khanas <xeno@altlinux.org> 2.23.0-alt1
- Initial build for ALT.
