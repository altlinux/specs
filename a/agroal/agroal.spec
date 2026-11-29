%define _unpackaged_files_terminate_build 1

Name: agroal
Version: 3.0.1
Release: alt1

Summary: Database connection pool for Java
License: Apache-2.0
Group: Development/Java
URL: https://github.com/agroal/agroal
VCS: https://github.com/agroal/agroal.git
BuildArch: noarch

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(de.thetaphi:forbiddenapis)
BuildRequires: mvn(eu.somatik.serviceloader-maven-plugin:serviceloader-maven-plugin)
BuildRequires: mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires: mvn(org.jboss:jboss-parent:pom:)

%description
Agroal provides a JDBC connection pool. This package contains its API and the
Maven parent POM.

%package pool
Summary: Agroal JDBC connection pool implementation
Group: Development/Java

%description pool
The Agroal pool implements the Agroal data source API.

%prep
%setup
# Build the API and pool consumed by Hibernate. The other modules require
# Spring Boot, Narayana or the upstream integration-test environment.
%pom_disable_module agroal-integration-tests
%pom_disable_module agroal-narayana
%pom_disable_module agroal-spring-boot-starter
%pom_disable_module agroal-test

%build
%mvn_package :agroal-parent %name
%mvn_package :agroal-api %name
%mvn_package :agroal-pool pool
%mvn_build -s -j

%install
%mvn_install

%files -f .mfiles-%name
%doc LICENSE.md

%files pool -f .mfiles-pool

%changelog
* Tue Nov 24 2026 Ivan Khanas <xeno@altlinux.org> 3.0.1-alt1
- Initial build for ALT.
