%define _unpackaged_files_terminate_build 1

Name: timingframework
Version: 7.4.3
Release: alt1

Summary: Framework for time-based animations in Java
License: Apache-2.0 AND BSD-3-Clause
Group: Development/Java
URL: https://github.com/akuhtz/timingframework
VCS: https://github.com/akuhtz/timingframework.git
BuildArch: noarch

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-java
BuildRequires: maven-local
BuildRequires: mvn(org.apache.maven.plugins:maven-source-plugin)
BuildRequires: java-21-openjdk-devel
BuildRequires: mvn(org.junit:junit-bom:pom:)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)

%description
Timing Framework provides animators, interpolators and timing sources for
time-based animations. This package contains the parent POM.

%package core
Summary: Core animation library for Timing Framework
Group: Development/Java

%description core
This package provides the timing and animation APIs used by Timing Framework.

%package swing
Summary: Swing integration for Timing Framework
Group: Development/Java

%description swing
This package supplies Swing timing sources, triggers and rendering adapters.

%package tests
Summary: Shared Java test fixtures for Timing Framework
Group: Development/Java

%description tests
This package provides the test classes and demonstration resources published by
the Timing Framework core module.

%package javadoc
Summary: API documentation for Timing Framework
Group: Development/Java

%description javadoc
This package contains the API documentation for Timing Framework.

%prep
%setup
%pom_remove_parent
%mvn_package :::sources: __noinstall
%mvn_package :::test-sources: __noinstall
%mvn_package :timingframework-core:jar:tests: tests
%mvn_package :timingframework-core core
%mvn_package :timingframework
%mvn_package :timingframework-swing swing

%build
%mvn_build -s

%install
%mvn_install

%files -f .mfiles
%doc timingframework-core/lib/LICENSE.txt

%files core -f .mfiles-core

%files swing -f .mfiles-swing

%files tests -f .mfiles-tests

%files javadoc -f .mfiles-javadoc

%changelog
* Tue Dec 08 2026 Ivan Khanas <xeno@altlinux.org> 7.4.3-alt1
- Initial build for ALT.
