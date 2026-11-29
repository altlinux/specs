%define _unpackaged_files_terminate_build 1

Name: yasson
Version: 3.0.5
Release: alt1

Summary: Jakarta JSON Binding implementation
License: EPL-2.0 OR BSD-3-Clause
Group: Development/Java
URL: https://github.com/eclipse-ee4j/yasson
VCS: https://github.com/eclipse-ee4j/yasson.git
BuildArch: noarch

Source: %name-%version.tar
Patch0: 0001-Build-against-the-Jakarta-CDI-API-in-Sisyphus.patch
Patch1: 0002-Keep-the-JSON-B-tests-independent-of-Weld-SE.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(jakarta.cdi:jakarta.cdi-api)
BuildRequires: mvn(jakarta.json:jakarta.json-api) >= 2.1.3
BuildRequires: mvn(jakarta.json.bind:jakarta.json.bind-api)
BuildRequires: mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-failsafe-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-javadoc-plugin)
BuildRequires: mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires: mvn(org.eclipse.ee4j:project:pom:)
BuildRequires: mvn(org.eclipse.parsson:parsson)
BuildRequires: mvn(org.hamcrest:hamcrest)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires: mvn(org.junit.platform:junit-platform-launcher)

Requires: mvn(jakarta.json:jakarta.json-api) >= 2.1.3

%description
Eclipse Yasson implements Jakarta JSON Binding. It converts Java objects
to JSON and reads JSON as Java objects.

%package javadoc
Summary: API documentation for Eclipse Yasson
Group: Development/Java

%description javadoc
API documentation for the Eclipse Yasson library.

%prep
%setup
%autopatch -p1

%pom_remove_plugin org.codehaus.mojo:buildnumber-maven-plugin
%pom_remove_plugin :maven-source-plugin

%build
%mvn_build -s

%install
%mvn_install

%files -f .mfiles-yasson
%doc LICENSE.md NOTICE.md

%files javadoc -f .mfiles-javadoc

%changelog
* Tue Nov 24 2026 Ivan Khanas <xeno@altlinux.org> 3.0.5-alt1
- Initial build for Sisyphus.
