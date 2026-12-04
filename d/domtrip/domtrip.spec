%define _unpackaged_files_terminate_build 1

Name: domtrip
Version: 1.9.0
Release: alt1

Summary: Lossless XML editing libraries for Java
License: EPL-2.0
Group: Development/Java
URL: https://maveniverse.eu/
VCS: https://github.com/maveniverse/domtrip
BuildArch: noarch

Source0: %name-%version.tar

BuildRequires(pre): rpm-macros-java
BuildRequires: maven-local
BuildRequires: java-21-openjdk-devel
BuildRequires: mvn(eu.maveniverse.maven.parent:parent:pom:)
BuildRequires: mvn(jaxen:jaxen)
BuildRequires: mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-jar-plugin)

BuildRequires: mvn(org.apache.maven.plugins:maven-surefire-plugin)
BuildRequires: mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(org.openjdk.jmh:jmh-core)
BuildRequires: mvn(org.openjdk.jmh:jmh-generator-annprocess)
BuildRequires: mvn(org.jdom:jdom2)
BuildRequires: mvn(org.dom4j:dom4j)

%description
Parent project object model for the DomTrip XML editing library.

%package core
Summary: DomTrip XML model, parser and editor
Group: Development/Java

%description core
DomTrip parses and edits XML while retaining document formatting.

%package jaxen
Summary: Jaxen XPath support for DomTrip
Group: Development/Java

%description jaxen
XPath 1.0 queries over DomTrip documents using the Jaxen library.

%package maven
Summary: Maven project document editing with DomTrip
Group: Development/Java

%description maven
DomTrip utilities for editing Maven POM files.

%prep
%setup

# Make release coordinates and timestamp available in the Gear source archive.
rm .mvn/extensions.xml .mvn/maven.config
sed -i -e 's/${nisse.jgit.dynamicVersion}/%version/g' \
    -e 's/${nisse.jgit.date}/2026-11-27T09:23:09Z/g' \
    pom.xml core/pom.xml jaxen/pom.xml maven/pom.xml
%pom_disable_module website
%pom_remove_plugin -r :maven-javadoc-plugin

%build
%mvn_build -s -j

%install
%mvn_install

%files -f .mfiles-domtrip
%doc LICENSE
%files core -f .mfiles-domtrip-core
%files jaxen -f .mfiles-domtrip-jaxen
%files maven -f .mfiles-domtrip-maven

%changelog
* Tue Dec 01 2026 Ivan Khanas <xeno@altlinux.org> 1.9.0-alt1
- Initial build for ALT.
