%define _unpackaged_files_terminate_build 1

Name: proxy-vole
Version: 2.0.2
Release: alt1

Summary: Java library for automatic proxy configuration detection
License: Apache-2.0
Group: Development/Java
URL: https://github.com/akuhtz/proxy-vole
VCS: https://github.com/akuhtz/proxy-vole.git

Source0: %name-%version.tar

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-17-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires: mvn(net.java.dev.jna:jna)
BuildRequires: mvn(net.java.dev.jna:jna-platform)
BuildRequires: mvn(com.sshtools:jini-lib)
BuildRequires: mvn(org.javadelight:delight-rhino-sandbox)
BuildRequires: mvn(org.mozilla:rhino-engine)
BuildRequires: mvn(org.slf4j:slf4j-api)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(ch.qos.logback:logback-classic)
BuildRequires: mvn(uk.org.webcompere:system-stubs-jupiter)

%description
Proxy Vole detects platform, browser and environment proxy settings and provides
a configurable Java ProxySelector, including support for PAC scripts.

%package javadoc
Summary: API documentation for %name
Group: Development/Java

%description javadoc
API documentation for Proxy Vole.

%prep
%setup -q
# System dependencies are installed separately; do not publish a bundled JAR.
%pom_remove_plugin :maven-assembly-plugin
%pom_remove_plugin :maven-source-plugin
%mvn_package :*:tests __noinstall

%build
# This test requires a non-loopback IPv4 address; Hasher exposes none to the
# test process, so retain testCompile and all other tests while excluding it.
%mvn_build -s -- '-Dtest=!PacScriptMethodsTest#testMyIpAddress'

%install
%mvn_install

%files -f .mfiles-proxy-vole
%doc LICENSE.md NOTICE.md CHANGELOG.md

%files javadoc -f .mfiles-javadoc

%changelog
* Fri Nov 13 2026 Ivan Khanas <xeno@altlinux.org> 2.0.2-alt1
- Initial build for ALT.
