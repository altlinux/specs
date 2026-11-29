%define _unpackaged_files_terminate_build 1

Name: jsonassert
Version: 1.5.3
Release: alt1

Summary: JSON assertions for Java tests
License: Apache-2.0
Group: Development/Java
URL: https://github.com/skyscreamer/JSONassert
VCS: https://github.com/skyscreamer/JSONassert.git
BuildArch: noarch

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-java
BuildRequires: maven-local
BuildRequires: java-17-openjdk-devel
BuildRequires: android-json-org-java
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.hamcrest:hamcrest)

%description
JSONassert compares JSON documents using strict or lenient matching rules.

%package javadoc
Summary: API documentation for JSONassert
Group: Development/Documentation

%description javadoc
API documentation for JSONassert.

%prep
%setup
# The target Android JSON implementation uses its original org.json GAV.
%pom_change_dep com.vaadin.external.google:android-json org.json:json
# Publication and website transports are unused in the offline RPM build.
%pom_remove_plugin org.sonatype.plugins:nexus-staging-maven-plugin
%pom_remove_plugin :maven-site-plugin
%pom_xpath_remove pom:build/pom:extensions

%build
%mvn_build

%install
%mvn_install

%files -f .mfiles
%doc LICENSE.txt

%files javadoc -f .mfiles-javadoc

%changelog
* Wed Nov 11 2026 Ivan Khanas <xeno@altlinux.org> 1.5.3-alt1
- Initial build for ALT.
