%define _unpackaged_files_terminate_build 1

Name: maveniverse-parent
Version: 65
Release: alt1

Summary: Maveniverse build parent POM
License: EPL-2.0
Group: Development/Java
URL: https://maveniverse.eu/
VCS: https://github.com/maveniverse/parent
BuildArch: noarch

Source0: %name-%version.tar

BuildRequires(pre): rpm-macros-java
BuildRequires: maven-local
BuildRequires: java-17-openjdk-headless
BuildRequires: mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-enforcer-plugin)

%description
Parent project object model shared by Maveniverse libraries and plugins.

%prep
%setup

# Upstream CI formatting and API audits have no part in RPM packaging.
%pom_remove_plugin com.diffplug.spotless:spotless-maven-plugin
%pom_remove_plugin org.gaul:modernizer-maven-plugin
%pom_remove_plugin :maven-scm-publish-plugin
%pom_xpath_remove "pom:build/pom:extensions/pom:extension[pom:groupId='eu.maveniverse.maven.njord']"

%build
%mvn_artifact -D type=pom pom.xml

%install
%mvn_install

%files -f .mfiles
%doc LICENSE

%changelog
* Tue Dec 01 2026 Ivan Khanas <xeno@altlinux.org> 65-alt1
- Initial build for ALT.
