%define _unpackaged_files_terminate_build 1

Name: apache-commons-secure-xml
Version: 1.1.1
Release: alt1

Summary: Secure-by-default JAXP factories for Java
License: Apache-2.0
Group: Development/Java
URL: https://commons.apache.org/proper/commons-secure-xml/
VCS: https://github.com/apache/commons-secure-xml
Source: %name-%version.tar
Patch0: 0001-Use-available-test-providers.patch
Patch1: 0002-Restore-JPMS-descriptor-generation.patch
BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(org.apache.commons:commons-parent:pom:)
BuildRequires: mvn(net.sf.saxon:Saxon-HE)
BuildRequires: mvn(com.fasterxml.woodstox:woodstox-core)
BuildRequires: mvn(xalan:xalan)
BuildRequires: mvn(xalan:serializer)
BuildRequires: mvn(xerces:xercesImpl)
BuildRequires: mvn(jakarta.xml.bind:jakarta.xml.bind-api)
BuildRequires: mvn(org.glassfish.jaxb:jaxb-runtime)
BuildRequires: mvn(org.apache.felix:org.apache.felix.framework)
BuildRequires: mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(org.junit.platform:junit-platform-launcher)
BuildRequires: mvn(org.mockito:mockito-core)
BuildRequires: mvn(org.vafer:jdependency)
BuildRequires: mvn(org.apache.maven.plugins:maven-failsafe-plugin)
BuildRequires: mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires: mvn(org.moditect:moditect-maven-plugin)

%description
Apache Commons Secure XML provides secure-by-default JAXP factories for
the JDK and external XML implementations.

%prep
%setup
%autopatch -p1
%pom_remove_plugin :maven-source-plugin

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%doc LICENSE.txt NOTICE.txt

%changelog
* Fri Nov 27 2026 Ivan Khanas <xeno@altlinux.org> 1.1.1-alt1
- Initial build for ALT.
