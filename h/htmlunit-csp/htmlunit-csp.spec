Name: htmlunit-csp
Version: 4.21.0
Release: alt1

Summary: Content Security Policy parser for HtmlUnit
License: Apache-2.0
Group: Development/Java
URL: https://github.com/HtmlUnit/htmlunit-csp
VCS: https://github.com/HtmlUnit/htmlunit-csp.git
BuildArch: noarch

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires: mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)

%description
Parses Content Security Policy directives for HtmlUnit.

%prep
%setup
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :maven-pmd-plugin
%pom_remove_plugin :spotbugs-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :central-publishing-maven-plugin

%build
%mvn_build -s -j

%install
%mvn_install

%files -f .mfiles-%name
%doc LICENSE

%changelog
* Tue Nov 24 2026 Ivan Khanas <xeno@altlinux.org> 4.21.0-alt1
- Initial build for ALT.
