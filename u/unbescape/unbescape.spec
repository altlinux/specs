Name:          unbescape
Version:       1.1.8
Release:       alt1
Summary:       Advanced yet easy to use escaping library for Java
License:       ASL 2.0
Group:         Development/Java
Url:           http://www.unbescape.org/
Vcs:           https://github.com/unbescape/unbescape.git
BuildArch:     noarch

Source0:       %name-%version.tar

BuildRequires(pre): rpm-macros-java
BuildRequires: rpm-build-java
BuildRequires: maven-local
BuildRequires: mvn(org.apache.maven.plugins:maven-failsafe-plugin)
BuildRequires: jpackage-17-compat
BuildRequires: mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-javadoc-plugin)

%description
Unbescape is a Java library aimed at performing fully-featured and
high-performance escape and unescape operations for:

- HTML (HTML5 and HTML 4)
- XML (XML 1.0 and XML 1.1)
- JavaScript
- JSON
- URI/URL
- CSS
- CSV (Comma-Separated Values)
- Java literals
- Java .properties files

%javadoc_package

%prep
%setup
%pom_xpath_set '/pom:project/pom:properties/pom:maven-failsafe-plugin.version' 3.5.6
%pom_xpath_set '/pom:project/pom:properties/pom:maven-surefire-plugin.version' 3.5.6
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-assembly-plugin
%pom_remove_plugin :maven-antrun-plugin
%pom_xpath_remove '/pom:project/pom:profiles'
%pom_xpath_remove '/pom:project/pom:distributionManagement'

%build
%mvn_build -s -- -Ddoclint=none

%install
%mvn_install

%files -f .mfiles-unbescape
%doc LICENSE.txt NOTICE.txt

%changelog
* Wed Dec 09 2026 Ivan Khanas <xeno@altlinux.org> 1.1.8-alt1
- Updated to 1.1.8.

* Fri May 22 2026 Ilfat Aminov <aminov@altlinux.org> 1.1.6-alt1
- First build for ALT.
