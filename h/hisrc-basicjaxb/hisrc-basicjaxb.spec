%define _unpackaged_files_terminate_build 1

Name: hisrc-basicjaxb
Version: 2.2.1
Release: alt1

Summary: Extensions and tools for the JAXB schema compiler
License: BSD-3-Clause
Group: Development/Java
URL: https://github.com/patrodyne/hisrc-basicjaxb
VCS: https://github.com/patrodyne/hisrc-basicjaxb.git
BuildArch: noarch

Source: %name-%version.tar
Patch0: 0001-Build-the-XJC-inheritance-plugin-with-JavaParser-3.patch
Patch1: 0002-Run-the-copy-strategy-tests-with-current-JTS.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(com.github.javaparser:javaparser-core)
BuildRequires: mvn(commons-beanutils:commons-beanutils)
BuildRequires: mvn(commons-io:commons-io)
BuildRequires: mvn(jakarta.activation:jakarta.activation-api)
BuildRequires: mvn(jakarta.xml.bind:jakarta.xml.bind-api)
BuildRequires: mvn(org.apache.ant:ant)
BuildRequires: mvn(org.apache.commons:commons-lang3)
BuildRequires: mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-javadoc-plugin)
BuildRequires: mvn(org.glassfish.jaxb:codemodel)
BuildRequires: mvn(org.glassfish.jaxb:jaxb-runtime)
BuildRequires: mvn(org.glassfish.jaxb:jaxb-xjc)
BuildRequires: mvn(org.glassfish.jaxb:xsom)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires: mvn(org.junit.platform:junit-platform-launcher)
BuildRequires: mvn(org.locationtech.jts:jts-core)
BuildRequires: mvn(org.slf4j:slf4j-api:2)

%description
HiSrc BasicJAXB provides extensions for JAXB's XJC compiler and Java
utilities for configuring schema-to-class generation.

%package ant
Summary: Ant integration for HiSrc BasicJAXB
Group: Development/Java

%description ant
Ant tasks for running the JAXB compiler.

%package plugins
Summary: HiSrc BasicJAXB XJC plugins
Group: Development/Java

%description plugins
XJC extensions for generated class inheritance, copy, equality and bindings.

%package runtime
Summary: HiSrc BasicJAXB runtime library
License: BSD-3-Clause AND GPL-2.0-only AND LGPL-2.1-only
Group: Development/Java

%description runtime
Runtime interfaces and strategies used by generated JAXB classes.

%package tools
Summary: HiSrc BasicJAXB plugin utilities
Group: Development/Java

%description tools
Utilities for working with JAXB model objects and implementing XJC plugins.

%package javadoc
Summary: API documentation for HiSrc BasicJAXB
Group: Development/Java

%description javadoc
API documentation for the BasicJAXB libraries and XJC plugins.

%prep
%setup
%autopatch -p1

%pom_disable_module shaded
%pom_disable_module testing
%pom_remove_plugin :maven-antrun-plugin
%pom_remove_plugin :maven-clean-plugin
%pom_remove_plugin :maven-install-plugin
%pom_remove_plugin :maven-release-plugin
%pom_remove_plugin :maven-site-plugin
%pom_xpath_remove "//pom:requirePluginVersions"
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :markdown-page-generator-plugin runtime
%pom_remove_plugin :plantuml-generator-maven-plugin plugins
%pom_remove_dep org.slf4j:slf4j-simple runtime plugins tools

%build
%mvn_package :hisrc-basicjaxb-ant ant
%mvn_package :hisrc-basicjaxb-plugins plugins
%mvn_package :hisrc-basicjaxb-runtime runtime
%mvn_package :hisrc-basicjaxb-tools tools
export JVM_SYS_ARGS="@$PWD/src/test/resources/jvmsystem.arguments"
%mvn_build -s

%install
%mvn_install

%files -f .mfiles-hisrc-basicjaxb-project
%doc LICENSE.md

%files ant -f .mfiles-ant

%files plugins -f .mfiles-plugins

%files runtime -f .mfiles-runtime

%files tools -f .mfiles-tools

%files javadoc -f .mfiles-javadoc

%changelog
* Tue Nov 24 2026 Ivan Khanas <xeno@altlinux.org> 2.2.1-alt1
- Initial build for Sisyphus.
