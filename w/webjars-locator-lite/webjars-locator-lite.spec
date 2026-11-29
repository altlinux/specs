Name: webjars-locator-lite
Version: 1.1.5
Release: alt1

Summary: Classpath resource lookup for WebJars
License: MIT
Group: Development/Java
URL: https://webjars.org
VCS: https://github.com/webjars/webjars-locator-lite
Source: %name-%version.tar
Patch: alt-offline-test-fixtures.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(org.jspecify:jspecify)
BuildRequires: mvn(org.junit:junit-bom:pom:)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)

%description
WebJars Locator Lite resolves asset versions and paths from metadata on the
Java classpath.

%prep
%setup -q
%autopatch -p1
%pom_remove_plugin org.sonatype.central:central-publishing-maven-plugin
%pom_remove_plugin org.apache.maven.plugins:maven-source-plugin
%pom_remove_plugin org.apache.maven.plugins:maven-javadoc-plugin
%pom_remove_dep org.webjars:bootstrap
%pom_remove_dep org.webjars:bootswatch-yeti
%pom_remove_dep org.webjars.bower:js-base64
%pom_remove_dep org.webjars.npm:jquery
%pom_remove_dep org.webjars.npm:react
%pom_remove_dep org.webjars:qrcodejs
%pom_remove_dep org.webjars:jquery-ui

%build
%mvn_package :webjars-locator-lite %name
%mvn_build -s -j

%install
%mvn_install

%files -f .mfiles-%name
%doc LICENSE.md README.md

%changelog
* Mon Nov 23 2026 Ivan Khanas <xeno@altlinux.org> 1.1.5-alt1
- Initial build for ALT.
