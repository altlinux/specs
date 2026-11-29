Name: htmlunit-cssparser
Version: 4.21.0
Release: alt1

Summary: CSS parser for HtmlUnit
License: Apache-2.0
Group: Development/Java
URL: https://github.com/HtmlUnit/htmlunit-cssparser
VCS: https://github.com/HtmlUnit/htmlunit-cssparser.git
BuildArch: noarch

Source: %name-%version.tar
Patch0: 0001-Generate-the-HtmlUnit-CSS-parser-with-the-system-Jav.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(commons-io:commons-io)
BuildRequires: mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires: mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires: mvn(org.codehaus.mojo:javacc-maven-plugin)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires: mvn(org.junit.platform:junit-platform-launcher)

%description
JavaCC-based Cascading Style Sheets parser and tokenizer for HtmlUnit.

%prep
%setup
%autopatch -p1
%pom_remove_plugin :maven-checkstyle-plugin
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
