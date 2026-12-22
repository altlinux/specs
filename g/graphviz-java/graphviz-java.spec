%define _unpackaged_files_terminate_build 1

Name: graphviz-java
Version: 0.18.1
Release: alt1
Summary: Java interface to Graphviz
License: Apache-2.0
Group: Development/Java
URL: https://github.com/nidi3/graphviz-java
VCS: https://github.com/nidi3/graphviz-java.git

Source: %name-%version.tar
Source1: %name.pom
Patch0: 0001-Use-the-system-Graphviz-engine-for-native-rendering.patch
Patch1: 0002-Exercise-the-system-Graphviz-backend-with-current-Mo.patch
Patch2: 0003-Test-graph-options-without-a-JavaScript-runtime.patch
Patch3: 0004-native-png-tests.patch
Patch4: 0005-Keep-OptionsTest-image-fixtures-immutable.patch

BuildArch: noarch
Requires: graphviz

BuildRequires(pre): rpm-macros-java
BuildRequires: fonts-ttf-dejavu
BuildRequires: graphviz
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: maven-surefire-provider-junit5
BuildRequires: mvn(com.google.code.findbugs:jsr305)
BuildRequires: mvn(commons-io:commons-io)
BuildRequires: mvn(io.github.blackears:svg-salamander)
BuildRequires: mvn(org.apache.commons:commons-exec)
BuildRequires: mvn(org.apache.maven.plugins:maven-javadoc-plugin)
BuildRequires: mvn(org.apache.xmlgraphics:batik-rasterizer)
BuildRequires: mvn(org.hamcrest:hamcrest)
BuildRequires: junit6
BuildRequires: junit6-platform-launcher
BuildRequires: mvn(org.mockito:mockito-core)
BuildRequires: mvn(org.slf4j:jul-to-slf4j:2)
BuildRequires: mvn(org.slf4j:slf4j-api:2)
BuildRequires: mvn(org.slf4j:slf4j-simple:2)

%description
Build and render Graphviz graphs from Java. The library uses the system
Graphviz executable for layout and supports the Batik and SVG Salamander
rasterizers.

%package javadoc
Summary: API documentation for Graphviz Java
Group: Development/Documentation

%description javadoc
API documentation for the Java interface to Graphviz.

%prep
%setup
%autopatch -p1
cd graphviz-java
# The upstream parent configures publishing and bundled JavaScript engines.
# Build and test the Java module with the distribution's native Graphviz.
install -m 0644 %SOURCE1 pom.xml
# Javadoc enumerates the source tree separately from Maven's compiler.
rm src/main/java/guru/nidi/graphviz/engine/{GraalJavascriptEngine,JdkJavascriptEngine,GraphvizJdkEngine,V8JavascriptEngine,GraphvizV8Engine}.java
%mvn_package :::sources: __noinstall
%mvn_package :graphviz-java

%build
cd graphviz-java
%mvn_build -s -- -Ddoclint=none

%install
cd graphviz-java
%mvn_install

%files -f graphviz-java/.mfiles
%doc LICENSE

%files javadoc -f graphviz-java/.mfiles-javadoc

%changelog
* Wed Dec 09 2026 Ivan Khanas <xeno@altlinux.org> 0.18.1-alt1
- Initial build for ALT.
