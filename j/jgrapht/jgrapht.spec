%define _unpackaged_files_terminate_build 1

%define oname jgrapht

Name:    jgrapht
Epoch:   1
Version: 1.5.3
Release: alt1
Summary: A free Java graph library that provides mathematical graph objs and algorithms
License: LGPL-2.1-or-later OR EPL-2.0
Group:   Development/Java
URL:     https://jgrapht.org/
VCS:     https://github.com/jgrapht/jgrapht.git

BuildArch: noarch

Source: %oname-%version.tar

BuildRequires(pre): rpm-macros-java
BuildRequires: maven-local
BuildRequires: maven-surefire-provider-junit5
BuildRequires: fonts-ttf-dejavu
BuildRequires: java-21-openjdk-devel
BuildRequires: mvn(org.sonatype.oss:oss-parent:pom:)
BuildRequires: mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-failsafe-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-javadoc-plugin)
BuildRequires: mvn(org.antlr:antlr4-maven-plugin)
BuildRequires: mvn(org.antlr:antlr4-runtime)
BuildRequires: mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires: mvn(org.jheaps:jheaps)
BuildRequires: mvn(org.apfloat:apfloat)
BuildRequires: mvn(org.apache.commons:commons-text)
BuildRequires: mvn(it.unimi.dsi:fastutil)
BuildRequires: mvn(com.google.guava:guava)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(org.junit.platform:junit-platform-suite)
BuildRequires: mvn(org.hamcrest:hamcrest)
BuildRequires: mvn(org.openjdk.jmh:jmh-core)
BuildRequires: mvn(org.openjdk.jmh:jmh-generator-annprocess)
BuildRequires: mvn(org.xmlunit:xmlunit-core)

%description
JGraphT is a free Java graph library that provides mathematical graph-theory
objects and algorithms.

%package io
Summary: Graph import and export formats for JGraphT
Group: Development/Java

%description io
Importers and exporters for DOT, GraphML, GML and other graph formats.

%package opt
Summary: Optimized JGraphT graph implementations
Group: Development/Java

%description opt
Graph implementations backed by optimized data structures.

%package guava
Summary: JGraphT adapters for Guava graphs
Group: Development/Java

%description guava
Adapters between JGraphT and Guava's graph interfaces.

%package javadoc
Group: Development/Java
Summary:        Javadocs for %{oname}
BuildArch: noarch

%description javadoc
This package contains the API documentation for %{oname}.

%prep
%setup -n %oname-%version
# The optional WebGraph adapters await the full DSI dependency chain.
%pom_disable_module jgrapht-unimi-dsi
%pom_remove_dep :jgrapht-unimi-dsi jgrapht-dist
# The JGraphX adapters require a Maven provider unavailable in Sisyphus.
%pom_disable_module jgrapht-ext
%pom_disable_module jgrapht-demo
%pom_remove_dep :jgrapht-ext jgrapht-dist
%pom_remove_dep :jgrapht-demo jgrapht-dist
# The system Guava module requires the separate failureaccess module.
%pom_xpath_set '/pom:project/pom:properties/pom:guava.version' 33.8.0.jre
guava_exclusions='/pom:project/pom:dependencies/pom:dependency[pom:artifactId="guava"]/pom:exclusions'
%pom_xpath_remove "$guava_exclusions/pom:exclusion[pom:artifactId='failureaccess']" jgrapht-guava
%pom_remove_plugin org.sonatype.central:central-publishing-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-assembly-plugin jgrapht-dist/pom.xml
%mvn_package :::sources: __noinstall
%mvn_package :jgrapht
%mvn_package :jgrapht-core
%mvn_package :jgrapht-dist __noinstall
%mvn_package :jgrapht-io io
%mvn_package :jgrapht-opt opt
%mvn_package :jgrapht-guava guava

%build
%mvn_build -s

%install
%mvn_install

%files -f .mfiles
%doc license-EPL.txt license-LGPL.txt

%files io -f .mfiles-io

%files opt -f .mfiles-opt

%files guava -f .mfiles-guava

%files javadoc -f .mfiles-javadoc

%changelog
* Tue Dec 08 2026 Ivan Khanas <xeno@altlinux.org> 1:1.5.3-alt1
- New version.
- Package the upstream graph I/O and extension modules.

* Fri Aug 27 2021 Igor Vlasenko <viy@altlinux.org> 1:1.0.1-alt1_jpp11
- java11 build

* Fri Nov 16 2018 Aleksei Nikiforov <darktemplar@altlinux.org> 1:1.0.1-alt1
- Updated to version 1.0.1.

* Thu Apr 19 2018 Igor Vlasenko <viy@altlinux.ru> 1:0.8.1-alt1_16jpp8
- java update

* Thu Nov 09 2017 Igor Vlasenko <viy@altlinux.ru> 1:0.8.1-alt1_15jpp8
- fc27 update

* Thu Nov 02 2017 Igor Vlasenko <viy@altlinux.ru> 1:0.8.1-alt1_14jpp8
- new jpp release

* Tue Nov 22 2016 Igor Vlasenko <viy@altlinux.ru> 1:0.8.1-alt1_13jpp8
- new fc release

* Tue Feb 02 2016 Igor Vlasenko <viy@altlinux.ru> 1:0.8.1-alt1_12jpp8
- new version

* Mon Sep 08 2014 Igor Vlasenko <viy@altlinux.ru> 1:0.8.1-alt1_7jpp7
- new release

* Mon Jul 28 2014 Igor Vlasenko <viy@altlinux.ru> 1:0.8.1-alt1_6jpp7
- new release

* Mon Mar 18 2013 Igor Vlasenko <viy@altlinux.ru> 1:0.8.1-alt1_5jpp7
- fc update

* Wed Dec 29 2010 Igor Vlasenko <viy@altlinux.ru> 0:0.8.2-alt1_1jpp6
- new version
