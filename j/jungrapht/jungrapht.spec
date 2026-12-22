%define _unpackaged_files_terminate_build 1

Name: jungrapht
Version: 1.4
Release: alt1
Summary: Graph layouts and visualization components for JGraphT
License: BSD-3-Clause
Group: Development/Java
URL: https://github.com/tomnelson/jungrapht-visualization
VCS: https://github.com/tomnelson/jungrapht-visualization.git
BuildArch: noarch

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-java
BuildRequires: maven-local
BuildRequires: mvn(org.apache.maven.plugins:maven-javadoc-plugin)
BuildRequires: java-21-openjdk-devel
BuildRequires: mvn(org.jgrapht:jgrapht-core)
BuildRequires: mvn(org.jgrapht:jgrapht-guava)
BuildRequires: mvn(org.jgrapht:jgrapht-io)
BuildRequires: mvn(org.slf4j:slf4j-api:2)
BuildRequires: mvn(ch.qos.logback:logback-classic)
BuildRequires: mvn(ch.qos.logback:logback-core)
BuildRequires: mvn(junit:junit)

%description
Jungrapht provides layouts and Swing visualization for JGraphT graphs.
This package contains the parent Maven project.

%package layout
Summary: Graph layout algorithms for Jungrapht
Group: Development/Java

%description layout
This package provides automatic graph layout algorithms and layout models.

%package visualization
Summary: Swing graph visualization for Jungrapht
Group: Development/Java

%description visualization
This package provides Swing components for displaying and interacting with graphs.

%package examples
Summary: Example programs for Jungrapht
Group: Development/Java

%description examples
This package contains Jungrapht visualization examples.

%package javadoc
Summary: API documentation for Jungrapht
Group: Development/Documentation

%description javadoc
This package contains the API documentation for Jungrapht.

%prep
%setup
%pom_remove_plugin com.coveo:fmt-maven-plugin
%pom_remove_plugin com.github.ekryd.sortpom:sortpom-maven-plugin
%pom_xpath_set pom:properties/pom:jgrapht.version 1.5.3
%pom_xpath_set pom:properties/pom:version.slf4j 2
%pom_xpath_set pom:properties/pom:version.logback 1.6.7
%mvn_package :::sources: __noinstall
%mvn_package :jungrapht-visualization-parent
%mvn_package :jungrapht-layout layout
%mvn_package :jungrapht-visualization visualization
%mvn_package :jungrapht-visualization-samples examples

%build
export MAVEN_OPTS="$MAVEN_OPTS -Djava.awt.headless=true"
%mvn_build -s

%install
%mvn_install

%files -f .mfiles
%doc LICENSE

%files layout -f .mfiles-layout

%files visualization -f .mfiles-visualization

%files examples -f .mfiles-examples

%files javadoc -f .mfiles-javadoc

%changelog
* Tue Dec 08 2026 Ivan Khanas <xeno@altlinux.org> 1.4-alt1
- Initial build for ALT.
